
import copy


def compare_state(state1, state2):
    for i in range(3):
        for j in range(3):
            if state1[i][j]!= state2[i][j]:
                return False
    return True

def find_blank_tile(state):
   
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                return i, j

def left(state):
  
    i, j = find_blank_tile(state)
    if j > 0:
        new_state = copy.deepcopy(state)
        new_state[i][j], new_state[i][j - 1] = new_state[i][j - 1], new_state[i][j]
        return new_state

    return None

def right(state):
 
    i, j = find_blank_tile(state)
    if j < 2:
        new_state = copy.deepcopy(state)
        new_state[i][j], new_state[i][j + 1] = new_state[i][j + 1], new_state[i][j]
        return new_state

    return None

def up(state):
    
    i, j = find_blank_tile(state)
    if i > 0:
        new_state = copy.deepcopy(state)
        new_state[i][j], new_state[i - 1][j] = new_state[i - 1][j], new_state[i][j]
        return new_state

    return None

def down(state):
   
    i, j = find_blank_tile(state)
    if i < 2:
        new_state = copy.deepcopy(state)
        new_state[i][j], new_state[i + 1][j] = new_state[i + 1][j], new_state[i][j]
        return new_state

    return None

def generate_successors(state):

    successors = []
    successors.append(left(copy.deepcopy(state)))
    successors.append(right(copy.deepcopy(state)))
    successors.append(up(copy.deepcopy(state)))
    successors.append(down(copy.deepcopy(state)))
    return [s for s in successors if s is not None]

def evaluate_state(state, goal_state):
    
    misplaced_tiles = 0
    for i in range(3):
        for j in range(3):
            if state[i][j] != goal_state[i][j]:
                misplaced_tiles += 1
    return misplaced_tiles  

def print_state(state):
    """Prints the state in a matrix format."""
    for row in state:
        print(row)

def hill_climbing(initial_state, goal_state):
    """Performs hill climbing search to solve the 8-puzzle, printing states and heuristic values."""
    current_state = initial_state
    print("Initial State:")
    print_state(current_state)

    

    while True:
        if compare_state(current_state, goal_state):
            print("Solution Found")
            break
        successors = generate_successors(current_state)

        print("\nPossible Next States and Heuristic Values:")
        for successor in successors:
            heuristic_value = evaluate_state(successor, goal_state)
            print_state(successor)
            print(f"Heuristic Value: {heuristic_value}")

        best_successor = None
        best_value = float('inf')  # Initialize with positive infinity
        for successor in successors:
            value = evaluate_state(successor, goal_state)
            if value < best_value:  # Find the minimum heuristic value
                best_successor = successor
                best_value = value

        if best_successor is None or best_value >= evaluate_state(current_state, goal_state):
            print("\nNo further improvement possible. Solution not found.")
            return current_state

        print(f"\nBest Successor Chosen:")
        print_state(best_successor)
        current_state = best_successor
        print("\nNext State:")
        print_state(current_state)

# Example usage
initial_state = [[2, 8, 3], [1, 6, 4], [7, 0, 5]]
goal_state = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]

hill_climbing(initial_state, goal_state)

