import random
import os
import time
import numpy as np
import msvcrt  # Built-in Windows library for non-blocking key presses

class Game2048:
    def __init__(self):
        self.board = np.zeros((4, 4), dtype=int)
        self.spawn_tile()
        self.spawn_tile()
        self.score = 0

    def spawn_tile(self):
        empty_cells = list(zip(*np.where(self.board == 0)))
        if empty_cells:
            r, c = random.choice(empty_cells)
            self.board[r][c] = 2 if random.random() < 0.9 else 4

    def slide_and_merge_row(self, row):
        non_zero = row[row != 0]
        new_row = []
        skip = False
        for i in range(len(non_zero)):
            if skip:
                skip = False
                continue
            if i + 1 < len(non_zero) and non_zero[i] == non_zero[i+1]:
                new_row.append(non_zero[i] * 2)
                self.score += non_zero[i] * 2
                skip = True
            else:
                new_row.append(non_zero[i])
        new_row.extend([0] * (4 - len(new_row)))
        return np.array(new_row)

    def move(self, direction):
        rotated_board = np.rot90(self.board, direction)
        old_board = rotated_board.copy()
        
        for i in range(4):
            rotated_board[i] = self.slide_and_merge_row(rotated_board[i])
            
        changed = not np.array_equal(old_board, rotated_board)
        self.board = np.rot90(rotated_board, -direction)
        return changed

    def is_game_over(self):
        if np.any(self.board == 0):
            return False
        for i in range(4):
            for j in range(3):
                if self.board[i][j] == self.board[i][j+1] or self.board[j][i] == self.board[j+1][i]:
                    return False
        return True

    def display(self, current_delay=None, is_paused=False, is_ai=True):
        os.system('cls' if os.name == 'nt' else 'clear')
        print(f"=== 2048 HYBRID AGENT === Score: {self.score}")
        
        if is_ai:
            status_str = 'PAUSED (Press P to Resume)' if is_paused else 'RUNNING'
            print(f"Speed Delay: {current_delay:.2f}s | Status: {status_str}")
            print("AI Controls: [S] Slower  |  [F] Faster  |  [P] Pause/Resume")
        else:
            print("User Controls: Use WASD keys to move | [Q] Quit")
            
        print("-" * 29)
        for row in self.board:
            print("|" + "|".join(f"{val:6}" if val != 0 else "      " for val in row) + "|")
            print("-" * 29)


class GreedyAgent:
    def __init__(self):
        # Corner-Snake Heuristic Matrix
        self.heuristic_matrix = np.array([
            [10000, 5000, 2000, 1000],
            [125,   250,  500,  750],
            [100,   75,   50,   25],
            [2,     3,    5,    10]
        ])

    def evaluate_board(self, board):
        """Pure Greedy Evaluation: Score = Board Weights + Empty Space Bonus"""
        empty_count = np.count_nonzero(board == 0)
        empty_bonus = empty_count * 500
        matrix_utility = np.sum(board * self.heuristic_matrix)
        return matrix_utility + empty_bonus

    def compute_greedy_move(self, game):
        """
        Pure Greedy Search (1-Step Hill Climbing):
        Simulates all 4 moves and immediately picks the one with the highest score.
        """
        best_score = -float('inf')
        best_move = -1
        
        for move in [0, 1, 2, 3]:  # 0: UP, 1: DOWN, 2: LEFT, 3: RIGHT
            # Clone game state
            sim_board = game.board.copy()
            
            # Simulate the move directly using a temporary board setup
            rotated_board = np.rot90(sim_board, move)
            for i in range(4):
                non_zero = rotated_board[i][rotated_board[i] != 0]
                new_row = []
                skip = False
                for k in range(len(non_zero)):
                    if skip:
                        skip = False
                        continue
                    if k + 1 < len(non_zero) and non_zero[k] == non_zero[k+1]:
                        new_row.append(non_zero[k] * 2)
                        skip = True
                    else:
                        new_row.append(non_zero[k])
                new_row.extend([0] * (4 - len(new_row)))
                rotated_board[i] = np.array(new_row)
            
            sim_final_board = np.rot90(rotated_board, -move)
            
            # If the move didn't change anything, it's invalid
            if np.array_equal(game.board, sim_final_board):
                continue
                
            # Evaluate the resulting board configuration immediately
            current_score = self.evaluate_board(sim_final_board)
            
            if current_score > best_score:
                best_score = current_score
                best_move = move

        return best_move


if __name__ == "__main__":
    game = Game2048()
    agent = GreedyAgent()
    
    print("Welcome to 2048 Puzzle solver!!!!!")
    print("Choose mode:")
    print("[1] AI Autoplay")
    print("[2] Manual User Play")
    mode = input("Enter choice (1 or 2): ").strip()
    
    autoplay = (mode == "1")
    frame_delay = 0.4  
    paused = False
    user_quit = False

    while not game.is_game_over() and not user_quit:
        if autoplay:
            # Non-blocking key check for AI Controls
            if msvcrt.kbhit():
                key = msvcrt.getch().decode('utf-8', errors='ignore').lower()
                if key == 's':    
                    frame_delay = min(2.0, frame_delay + 0.1)
                elif key == 'f':  
                    frame_delay = max(0.02, frame_delay - 0.05)
                elif key == 'p':  
                    paused = not paused

            game.display(current_delay=frame_delay, is_paused=paused, is_ai=True)
            
            if paused:
                time.sleep(0.1)
                continue

            move = agent.compute_greedy_move(game)
            if move != -1:
                game.move(move)
                game.spawn_tile()
            else:
                # Fallback layout shift if standard greedy paths are blocked
                for m in [0, 2, 3, 1]: 
                    if game.move(m):
                        game.spawn_tile()
                        break
            time.sleep(frame_delay)
            
        else:
            # Manual Mode with responsive single-key detection
            game.display(is_ai=False)
            print("Your turn! Press a key (W/A/S/D)...")
            
            key = msvcrt.getch().decode('utf-8', errors='ignore').lower()
            moved = False
            
            # Maps keyboard keys precisely to directional matrix rotations
            if key == 'w': moved = game.move(0)    # Up
            elif key == 's': moved = game.move(1)  # Down
            elif key == 'a': moved = game.move(2)  # Left
            elif key == 'd': moved = game.move(3)  # Right
            elif key == 'q': 
                user_quit = True
                break
                
            if moved:
                game.spawn_tile()
            elif not user_quit:
                print("Invalid Move or Wall Hit!")
                time.sleep(0.25)

    # Final visual completion layout refresh
    game.display(current_delay=frame_delay, is_paused=False, is_ai=autoplay)
    if user_quit:
        print(f"Session terminated by User. Final Score attained: {game.score}")
    else:
        print(f"Game Over! Final Score reached: {game.score}")