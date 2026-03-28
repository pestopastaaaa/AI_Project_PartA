# COMP30024 Artificial Intelligence, Semester 1 2026
# Project Part A: Single Player Cascade
from .core import *
from .core import CellState, Coord, Direction, Action, MoveAction, EatAction, CascadeAction, PlayerColor
from .utils import render_board
from queue import Queue
from dataclasses import dataclass
from typing import Union
import heapq
import math 


def search(
    board: dict[Coord, CellState]
) -> list[Action] | None:
    """
    This is the entry point for your submission. You should modify this
    function to solve the search problem discussed in the Part A specification.
    See `core.py` for information on the types being used here.

    Parameters:
        `board`: a dictionary representing the initial board state, mapping
            coordinates to `CellState` instances (each with a `.color` and
            `.height` attribute).

    Returns:
        A list of actions (MoveAction, EatAction, or CascadeAction), or `None`
        if no solution is possible.
    """

    # The render_board() function is handy for debugging. It will print out a
    # board state in a human-readable format. If your terminal supports ANSI
    # codes, set the `ansi` flag to True to print a colour-coded version!
    print(render_board(board, ansi=True))

    # Do some impressive AI stuff here to find the solution...
    # ...
    # ... (your solution goes here!)
    # ...

    #@dataclass(frozen=True)
    class State:
        def __init__(self, board, seq):
            self.board = board
            self.seq = seq

    
    def create_state(board, seq):
        return State(board, seq)
    
    #g(n)
    def g(state):
        return len(state.seq)
    
   

    #explore a state
    def expand(state):
        red_pieces = sorted(
            [c for c, cell in state.board.items()
             if cell.color == PlayerColor.RED],
             key=lambda c: (c.r, c.c)
        )

        #CASCADE FIRST
        for coord in red_pieces:
            for new_state in generate_cascade(state, coord):
                push_state(new_state)

        #MOVE / EAT
        for coord in red_pieces:
            for new_state in generate_moves(state, coord):
                push_state(new_state)
    
    #GENERATES MOVES
    def generate_moves(state, coord):
        results = []
        start_cell = state.board[coord]

        for direction in Direction:
            try:
                target = coord + direction
                target_cell = state.board.get(target)

                #decide action
                if target_cell and target_cell.color == PlayerColor.BLUE: 
                    if start_cell.height < target_cell.height:
                        continue
                    action = EatAction(coord, direction)
                  
                else:
                    action = MoveAction(coord, direction)
                
                
                new_board = updateBoardMove(copy_board(state.board), coord, target)

                new_seq = state.seq + [action]
                results.append(create_state(new_board, new_seq))

            except ValueError:
                continue
        
        return results
    
    #GENERATES CASCADE
    def generate_cascade(state, coord):
        results = []
        height = state.board[coord].height

        if height < 2:
            return results
        
        for direction in Direction:
            new_board = copy_board(state.board)
            del new_board[coord]

            path = coord

            for i in range(1, height + 1):
                try:
                    path = path + direction

                    if path in new_board and new_board[path].is_stack:
                        pushStacks(new_board, path, direction)

                    new_board[path] = CellState(PlayerColor.RED, 1)
                
                except ValueError:
                    break
            action = CascadeAction(coord, direction)
            new_seq = state.seq + [action]

            results.append(create_state(new_board, new_seq))
        
        return results


        
                
    # the goal is having no blue pieces left
    def is_goal(board):
        for cell in board.values():
            if cell.color == PlayerColor.BLUE:
                return False
        return True
    
    #pushing state to priority queue
    def push_state(state):
        key = board_to_key(state.board)
        cost = g(state)

        if key not in visited or cost < visited[key]:
            heuristic_val = heuristic(state.board)
            visited[key] = cost
            count[0] += 1

            f = cost + heuristic_val

            t_dist = total_dist_sum(state.board)
            heapq.heappush(priorityQueue, (
                           f, 
                           heuristic_val,
                           t_dist,
                           -cost,
                           count[0],
                           state))
    
    

    def total_dist_sum(board):
        # Sum of all (min reach to each blue)
        # This helps the AI prefer a state where it's 1 step closer to ANY blue
        # even if the 'hardest' blue hasn't changed.
        reds = [(c, cell.height) for c, cell in board.items() if cell.color == PlayerColor.RED]
        blues = [c for c, cell in board.items() if cell.color == PlayerColor.BLUE]
        if not blues or not reds: return 0
        return sum(min(manDistance(b, r_c) for r_c, _ in reds) for b in blues)



    #calculates manhattan distance
    def manDistance(a,b):
        return abs(a.r - b.r) + abs(a.c - b.c)
    
    #calculate a pieces minimum distance from edge of board
    def dist_to_edge(a):
        return min(a.r, 7 - a.r, a.c, 7 - a.c)
    
    #

    #goes through the board and finds axial distance between red and blue coords
    #returns the smallest axial distance on the board bw red and blue piece




    def heuristic(board):
        redCoords = []
        blueCoords = []

        for coord, cell in board.items():
            if cell.color == PlayerColor.RED:
                redCoords.append((coord, cell.height))
            if cell.color == PlayerColor.BLUE:
                blueCoords.append((coord, cell.height))
        
        #if there are no blue pieces remaining -> that's our goal
        if not blueCoords:
            return 0
        
        if not redCoords:
            return 9999
        
        max_min_dist = float('inf')
        redHeightMinDist = 1

        H_max_red = max(h for _, h in redCoords)
        H_min_blue = max(h for _, h in blueCoords)

        #Merge penalty
        h_merge = 1 if H_max_red < H_min_blue else 0

        max_bottleneck = 0

        #Cluster penalty

        
        
        for b_coord, _ in blueCoords:
                best_reach_for_this_blue = min(
                    max(1,manDistance(b_coord, r_coord) - r_h + 1)
                    for r_coord, r_h in redCoords)

                if best_reach_for_this_blue > max_bottleneck:
                    max_bottleneck = best_reach_for_this_blue
        
        return h_merge + int(max_bottleneck)
            

        
    


    

    
    


    #sorry i did write this :(, it's curly brackets cus smth abt a dict
    def copy_board(board):
        return board.copy() 


        """"
        COULD BE ERROR 
        return{
            coord: CellState(cell.color, cell.height)
            for coord, cell in board.items()
        }
        """
    

    
    #Updates the board depending on the move
    def updateBoardMove(board, start, target):
        #print(f"\nUpdating board: {start} -> {target}") #DEBUG
        start_cell = board[start]
        target_cell = board.get(target) 

        #If target cell is empty, can move
        if target_cell is None or target_cell.is_empty:
            board[target] = CellState(start_cell.color, start_cell.height)
        
        #If target is the same colour as start, we want to merge
        elif start_cell.color == target_cell.color:
            newHeight = start_cell.height + target_cell.height
            board[target] = CellState(start_cell.color, newHeight)

        #If target cell is enemy cell and height is less than ours, we eat
        elif target_cell.color != start_cell.color:
            if (start_cell.height >= target_cell.height):
                board[target] = CellState(start_cell.color, start_cell.height)
            else:
                return board
        
        #board[start] = CellState(None, 0)
        del board[start]
        return board

    
    #This gives a unique tuple key for the board
    def board_to_key(board):
        return tuple(
            sorted((coord, cell.color, cell.height) 
                    for coord, cell in board.items() 
                    if cell.color is not None)
        )




    def pushStacks(newBoard, landingCoord, direction):
        #find chain (touching stacks) need to reverse push them to avoid overwrite
        curr = landingCoord
        chain = []
        while curr in newBoard and newBoard[curr].is_stack:
            chain.append(curr)
            try:
                curr = curr + direction
            except ValueError:
                break
        #handle chain movement 
        chain.reverse()
        for coord in chain:
            CellStateToMove = newBoard[coord]
            del newBoard[coord]
            try: 
                target = coord + direction
                newBoard[target] = CellStateToMove
            except ValueError:
                continue
    







    ### this is where the main queue logic and search logic is going ###

    priorityQueue = []
    visited = {}
    count = [0] 


    #init = createInitialState(board)
    init = create_state(board, [])




    #h = count_blue_clusters(board)

    #what would the action priority even be for an initial state? 
    #would it be 3, because that's what it returns if not eat, move or cascade 

    push_state(init)

    


    

    while priorityQueue:
        _, _, _, _, _, curr = heapq.heappop(priorityQueue)
        if is_goal(curr.board):


            print(f"Visited states: {len(visited)}")
            print(render_board(curr.board, ansi=True))
            return curr.seq
        
        curr_key = board_to_key(curr.board)
        
        if curr_key not in visited or len(curr.seq) <= visited[curr_key]:
            expand(curr)
        
    return None

    

























































