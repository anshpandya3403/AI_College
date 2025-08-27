from sys import argv
from time import time
from node import *

class Solution(object):
 def __init__(self, start, goal):
        self.start = start
        self.goal = goal

 
      
      
 
 def print_path(self, state):
        path = []
        while state:
            path.append(state)
            state = state.prev
        path.reverse()
        print("\n-->\n".join([str(state) for state in path]))

 def steepest_ascent_hill_climbing(self):
        """Run steepest ascent hill climbing search."""
        #TODO Implement hill climbing.
        stack = [self.start]

        while stack:
            state = stack.pop()
            if state == self.goal:
                self.print_path(state)
                print ("Find solution")
                break

            h_val = state.manhattan_distance() + state.hamming_distance()
            next_state = False
            for s in state.next():
                print(s)
                h_val_next = s.manhattan_distance() + s.hamming_distance()
                if h_val_next < h_val:
                    next_state = s
                    h_val = h_val_next

            if next_state: 
                stack.append(next_state)
            else:
                self.print_path(state)
                print ("Cannot find solution")
     
 def hill_climbing(self):
        """Run hill climbing search."""
        #TODO Implement hill climbing.
        stack = [self.start]

        while stack:
            state = stack.pop()
            if state == self.goal:
                self.print_path(state)
                print ("Found solution")
                break

            h_val = state.manhattan_distance() + state.hamming_distance()
            next_state = False
            for s in state.next():
                h_val_next = s.manhattan_distance() + s.hamming_distance()
                if h_val_next < h_val:
                    next_state = s
                    h_val = h_val_next
                    stack.append(next_state)
                    break

            if not next_state:
                self.print_path(state)
                print ("Cannot find solution")
if __name__ == "__main__":
    

    #Unit test
    print("Search for solution\n")
    start = Node([0,2,1,4,5,3,8,7,6])
    goal = Node([1,2,0,4,5,3,8,7,6])

    search = Solution(start,goal)
    start_time = time()
    search.steepest_ascent_hill_climbing()
    end_time = time()
    elapsed = end_time - start_time
    print (f"Search time:{elapsed}") 