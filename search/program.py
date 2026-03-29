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
    

def get_canonical_key(board: dict, reds, blues):
    """
    An optimized symmetry breaker using coordinate flattening and integer mapping.
    Reduces memory overhead and speeds up A* comparison logic.
    """
    # 1. Map colors to integers (much faster than string comparison)
    # RED = 0, BLUE = 1
    color_map = {PlayerColor.RED: 0, PlayerColor.BLUE: 1}
    
    # 2. Flatten the board into a simple list of (pos, color_int, height)
    # pos = r * 8 + c (turns a 2D coordinate into a single number 0-63)
    pieces = [(c.r * 8 + c.c, color_map[board[c].color], board[c].height) 
              for c in (reds | blues)]

    def get_symmetries(pts):
        """Generator that yields all 8 dihedral transformations of the piece list."""
        curr = pts
        for _ in range(4):
            # Sort is required so the tuple comparison is 'stable'
            yield tuple(sorted(curr))
            # Horizontal Flip: (r, c) -> (r, 7-c) 
            # In flattened terms: (pos // 8) * 8 + (7 - (pos % 8))
            yield tuple(sorted([((p // 8) * 8 + (7 - (p % 8)), col, h) for p, col, h in curr]))
            # Rotate 90 CW: (r, c) -> (c, 7-r)
            # In flattened terms: (pos % 8) * 8 + (7 - (pos // 8))
            curr = [((p % 8) * 8 + (7 - (p // 8)), col, h) for p, col, h in curr]

    # 3. Use a generator with min() to avoid creating a massive list in RAM
    return min(get_symmetries(pieces))



def search(
    board: dict[Coord, CellState]
) -> list[Action] | None:
    
    priorityQueue = []
    visited = {}
    count = [0]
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
        def __init__(self, board, seq, reds, blues):
            self.board = board
            self.seq = seq
            self.reds = reds
            self.blues = blues 

            

    
    def create_state(board, seq, reds, blues):
        return State(board, seq, reds, blues)
    
    #g(n)
    def g(state):
        return len(state.seq)
    
   

    #explore a state
    def expand(state):
        


        #CASCADE FIRST
        for coord in state.reds:
            for new_state in generate_cascade(state, coord):
                push_state(new_state)

        #MOVE / EAT
        for coord in state.reds:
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


                if state.seq:
                    last_action = state.seq[-1]
                    if isinstance(last_action, MoveAction) and target == last_action.coord:
                        if not target_cell:
                            continue

                #decide action
                if target_cell and target_cell.color == PlayerColor.BLUE: 
                    if start_cell.height < target_cell.height:
                        continue
                    action = EatAction(coord, direction)
                  
                else:
                    action = MoveAction(coord, direction)
                
                
                new_board = updateBoardMove(copy_board(state.board), coord, target)

                new_reds = set(state.reds)
                new_blues = set(state.blues)
                
                new_reds.remove(coord)
                #new_reds.add(target)

                if target_cell and target_cell.color == PlayerColor.BLUE:
                    new_blues.remove(target)
                    new_reds.add(target)
                elif target_cell and target_cell.color == PlayerColor.RED:
                    pass
                else:
                    new_reds.add(target)





                new_seq = state.seq + [action]
                results.append(create_state(new_board, new_seq, frozenset(new_reds), frozenset(new_blues)))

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

            new_reds = frozenset()

            action = CascadeAction(coord, direction)
            new_seq = state.seq + [action]
            
            new_reds = frozenset([r for r, cell in new_board.items() if cell.color == PlayerColor.RED])
            new_blues = frozenset([b for b, cell in new_board.items() if cell.color == PlayerColor.BLUE])

            results.append(create_state(new_board, new_seq, new_reds, new_blues))
            
        
        return results


        
                
    # the goal is having no blue pieces left
    def is_goal(state):
        if state.blues: 
                return False
        return True
    
    #pushing state to priority queue
    def push_state(state):
        nonlocal visited, priorityQueue     

        key = get_canonical_key(state.board, state.reds, state.blues)
        cost = g(state)

        if key not in visited or cost < visited[key]:
            heuristic_val = heuristic(state.board, state.reds, state.blues)
            visited[key] = cost
            count[0] += 1

            f = cost + heuristic_val

            heapq.heappush(priorityQueue, (
                           f, 
                           len(state.blues),
                           heuristic_val,
                           -cost,
                           count[0],
                           state))
    
    




    #calculates manhattan distance
    def manDistance(a,b):
        return abs(a.r - b.r) + abs(a.c - b.c)
    
    #calculate a pieces minimum distance from edge of board
    def dist_to_edge(a):
        return min(a.r, 7 - a.r, a.c, 7 - a.c)
    
    #

    #goes through the board and finds axial distance between red and blue coords
    #returns the smallest axial distance on the board bw red and blue piece




    def heuristic(board, reds, blues):
        red_data = [(r, board[r].height) for r in reds]
        blue_data = [(b, board[b].height) for b in blues]
                 
        
        #if there are no blue pieces remaining -> that's our goal
        if not blues:
            return 0
        
        if not reds:
            return 9999
  

        H_max_red = max(h for _, h in red_data)
        H_min_blue = max(h for _, h in blue_data)


        #Merge penalty
        h_merge = 1 if H_max_red < H_min_blue else 0
        
        #calulating unique rows and columns as a red piece could only knock out blue pieces in a single row or column in the best case, 
        #it is admissible to add a single action for each unique column OR row, using max. 
        #u_r = len({coord.r for coord, _ in blue_data})
        #u_c = len({coord.c for coord, _ in blue_data})

        #unique_penalty = max(0, max(u_r,u_c) - 1)     

        max_bottleneck = 0
        

        
        for b_coord, _ in blue_data:
                best_reach_for_this_blue = min(
                    max(1,manDistance(b_coord, r_coord) - r_h)
                    for r_coord, r_h in red_data)
                #best_reach_for_this_blue = min(
                    #max(1,manDistance(b_coord, r_coord) - r_h + 1)
                    #for r_coord, r_h in red_data)

                if best_reach_for_this_blue > max_bottleneck:
                    max_bottleneck = best_reach_for_this_blue
        
        return h_merge + int(max_bottleneck)  #unique_penalty
            

        
    


    


    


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
        while curr in newBoard:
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
                pass
    


    ### this is where the main queue logic and search logic is going ###


    red_init = frozenset([r for r, cell in board.items() if cell.color == PlayerColor.RED])
    blue_init = frozenset([b for b, cell in board.items() if cell.color == PlayerColor.BLUE])
    
    #init = createInitialState(board)
    init = create_state(board, [], red_init, blue_init)

    #start_key = get_canonical_key(init.board)
    #visited = {start_key: 0}


    #h = count_blue_clusters(board)

    #what would the action priority even be for an initial state? 
    #would it be 3, because that's what it returns if not eat, move or cascade 

    push_state(init)

    


    

    while priorityQueue:
        _, _, _, _, _,curr = heapq.heappop(priorityQueue)
        if is_goal(curr):


            print(f"Visited states: {len(visited)}")
            print(render_board(curr.board, ansi=True))
            return curr.seq
        
        #curr_key = board_to_key(curr.board)
        canonical_key = get_canonical_key(curr.board, curr.reds, curr.blues)
        
        if len(curr.seq) > visited.get(canonical_key, -1):
            continue
        
        expand(curr)
        
    return None

    

























































