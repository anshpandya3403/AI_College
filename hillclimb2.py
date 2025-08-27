import random

def generate_initial_state():
    
    puzzle = [i for i in range(9)]
    random.shuffle(puzzle)
    return tuple(puzzle)

def find_blank_tile(state):
   
    for i in range(9):
        if state[i] == 0:
            return i

def generate_successors(state):
    
    blank_tile = find_blank_tile(state)
    successors = []
    if blank_tile in [0, 1, 2]:
        successors.append(tuple(state[i] if i != blank_tile else state[i+3] for i in range(9)))
    if blank_tile in [3, 4, 5]:
        successors.append(tuple(state[i] if i != blank_tile else state[i-3] for i in range(9)))
        successors.append(tuple(state[i] if i != blank_tile else state[i+1] for i in range(9)))
        successors.append(tuple(state[i] if i != blank_tile else state[i-1] for i in range(9)))
    if blank_tile in [6, 7, 8]:
        successors.append(tuple(state[i] if i != blank_tile else state[i-3] for i in range(9)))
        successors.append(tuple(state[i] if i != blank_tile else state[i-1] for i in range(9)))
    return successors

def evaluate_state(state, goal_state):
    """Evaluates the state based on the number of misplaced tiles."""
    misplaced_tiles = 0
    for i in range(9):
        if state[i] != goal_state[i]:
            misplaced_tiles += 1
    return -misplaced_tiles  # Negative to maximize

def print_state(state):
    """Prints the state in a matrix format."""
    for i in range(3):
        print(state[i*3:i*3+3])

def hill_climbing(initial_state, goal_state):
    """Performs hill climbing search to solve the 8-puzzle, printing states and heuristic values."""
    current_state = initial_state
    print("Initial State:")
    print_state(current_state)

    while True:
        successors = generate_successors(current_state)

        print("\nPossible Next States and Heuristic Values:")
        for successor in successors:
            heuristic_value = evaluate_state(successor, goal_state)
            print_state(successor)
            print(f"Heuristic Value: {heuristic_value}")

        best_successor = None
        best_value = float('-infinity')
        for successor in successors:
            value = evaluate_state(successor, goal_state)
            if value > best_value:
                best_successor = successor
                best_value = value

        if best_successor is None:
            print("\nNo further improvement possible. Solution not found.")
            return current_state

        print(f"\nBest Successor Chosen: {best_successor}")
        current_state = best_successor
        print("\nNext State:")
        print_state(current_state)

# Example usage
initial_state = generate_initial_state()
goal_state = (0, 1, 2, 3, 4, 5, 6, 7, 8)

solution = hill_climbing(initial_state, goal_state)
print("\nFinal State:")
print_state(solution)