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
    
def get_canonical_key(board_dict, reds, blues):
    # Create one stable list of pieces
    p = []
    for c in reds: p.append((c.r, c.c, 0, board_dict[c].height))
    for c in blues: p.append((c.r, c.c, 1, board_dict[c].height))
    p.sort(key=lambda x: (x[2], x[3])) # Color, then Height
    
    # Generate 8 symmetries and return the min tuple
    # This collapses the search space by 8x for Test 19 and 37
    return min(
        tuple(sorted((r, c, cl, h) for r, c, cl, h in p)),
        tuple(sorted((r, 7-c, cl, h) for r, c, cl, h in p)),
        tuple(sorted((c, 7-r, cl, h) for r, c, cl, h in p)),
        tuple(sorted((c, r, cl, h) for r, c, cl, h in p)),
        tuple(sorted((7-r, 7-c, cl, h) for r, c, cl, h in p)),
        tuple(sorted((7-r, c, cl, h) for r, c, cl, h in p)),
        tuple(sorted((7-c, r, cl, h) for r, c, cl, h in p)),
        tuple(sorted((7-c, 7-r, cl, h) for r, c, cl, h in p))
    )

"""
def get_canonical_key(board: dict, reds, blues):
    
    #Ultra-fast loop unrolled symmetry generation.
    
    s1, s2, s3, s4, s5, s6, s7, s8 = [], [], [], [], [], [], [], []
    
    # Process Reds (color = 0)
    for c in reds:
        r, c_c, h = c.r, c.c, board[c].height
        s1.append((r, c_c, 0, h))
        s2.append((r, 7-c_c, 0, h))
        s3.append((c_c, 7-r, 0, h))
        s4.append((c_c, r, 0, h))
        s5.append((7-r, 7-c_c, 0, h))
        s6.append((7-r, c_c, 0, h))
        s7.append((7-c_c, r, 0, h))
        s8.append((7-c_c, 7-r, 0, h))
        
    # Process Blues (color = 1)
    for c in blues:
        r, c_c, h = c.r, c.c, board[c].height
        s1.append((r, c_c, 1, h))
        s2.append((r, 7-c_c, 1, h))
        s3.append((c_c, 7-r, 1, h))
        s4.append((c_c, r, 1, h))
        s5.append((7-r, 7-c_c, 1, h))
        s6.append((7-r, c_c, 1, h))
        s7.append((7-c_c, r, 1, h))
        s8.append((7-c_c, 7-r, 1, h))

    # Return the smallest tuple instantly
    return min(tuple(sorted(s1)), tuple(sorted(s2)), tuple(sorted(s3)), tuple(sorted(s4)),
               tuple(sorted(s5)), tuple(sorted(s6)), tuple(sorted(s7)), tuple(sorted(s8)))
"""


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

            self.key = get_canonical_key(board, reds, blues)

            

    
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

                # inverse action pruning 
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

                    if path in new_board:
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
        cost = len(state.seq)
        key = state.key
        
        if visited.get(key, 9999) <= cost:
            return
                
        
        heuristic_val = heuristic(state.board, state.reds, state.blues)

        # ADD THIS: DEAD END PRUNING
        if heuristic_val >= 9999:
            return # Throw it in the trash, don't put it in the queue!

        
        

        """
        if key not in visited or cost < visited[key]:
            heuristic_val = heuristic(state.board, state.reds, state.blues)
            visited[key] = cost
            count[0] += 1

            f = cost + heuristic_val
            """
        
        visited[key] = cost
        count[0] +=1

        heapq.heappush(priorityQueue, (
                           cost + heuristic_val, 
                           len(state.blues),
                           -cost,
                           count[0],
                           state))
    






    #calculates manhattan distance
    def manDistance(a,b):
        return abs(a.r - b.r) + abs(a.c - b.c)


    """
    #BEST ONE
    def heuristic(board, reds, blues):
        if not blues:
            return 0
        if not reds:
            return 9999
        
        # Unpack for speed
        red_data = [(r.r, r.c, board[r].height) for r in reds]
        blue_data = [(b.r, b.c, board[b].height) for b in blues]

        # --- SUBGOAL 1: Execution Phase (Grid Penalty) ---
        # Minimum firing actions (Eats or Cascades) to clear the remaining pieces.
        u_r = len(set(r for r, c, _ in blue_data))
        u_c = len(set(c for r, c, _ in blue_data))
        h_grid = min(u_r, u_c)

        # --- SUBGOAL 2: Preparation Phase (Merge Tax) ---
        # If Red cannot cascade (max height 1) AND cannot eat (Blue is too tall),
        # Red must spend at least 1 Move action to merge before it can fire.
        H_max_red = max(h for _, _, h in red_data)
        H_min_blue = min(h for _, _, h in blue_data)
        h_merge = 1 if H_max_red == 1 and H_min_blue > 1 else 0

        # --- SUBGOAL 3: Alignment Phase (Gap Closing) ---
        # Minimum moves to get into firing position. We use the sum of all red heights
        # (H_total_red) as the maximum theoretical reach. This guarantees we never
        # overestimate, even if you merge pieces to increase your cascade range.
        H_total_red = sum(h for _, _, h in red_data)
        
        h_move = 0
        for b_r, b_c, _ in blue_data:
            min_align_for_piece = 999
            
            for r_r, r_c, _ in red_data:
                dx = abs(b_r - r_r)
                dy = abs(b_c - r_c)
                
                # 'align' is the minimum orthogonal steps just to get into the same row or col
                align = min(dx, dy)
                # 'gap' is the remaining distance outside of our theoretical maximum reach
                gap = max(0, max(dx, dy) - H_total_red)
                
                # Total pure movement actions required
                moves = align + gap
                
                if moves < min_align_for_piece:
                    min_align_for_piece = moves
                    
            if min_align_for_piece > h_move:
                h_move = min_align_for_piece

        # Because Moving, Merging, and Firing are strictly distinct requirements,
        # we can safely ADD them to create an incredibly tight lower bound.
        return h_grid + h_merge + h_move
    """


    def heuristic(board, reds, blues):
        if not blues:
            return 0
        if not reds:
            return 9999
        
        # Unpack for speed
        red_data = [(r.r, r.c, board[r].height) for r in reds]
        blue_data = [(b.r, b.c, board[b].height) for b in blues]

        # --- SUBGOAL 1: Execution Phase (Grid Penalty) ---
        u_r = len(set(r for r, c, _ in blue_data))
        u_c = len(set(c for r, c, _ in blue_data))
        h_grid = min(u_r, u_c)

        # --- SUBGOAL 2: Preparation Phase (Merge Tax) ---
        H_max_red = max(h for _, _, h in red_data)
        H_min_blue = min(h for _, _, h in blue_data)
        h_merge = 1 if H_max_red == 1 and H_min_blue > 1 else 0

        # --- SUBGOAL 3: Alignment Phase (Simplified Merge Trade-off) ---
        h_move = 0
        for b_r, b_c, _ in blue_data:
            min_cost_for_b = 999
            
            for r_base_r, r_base_c, r_base_h in red_data:
                dx = abs(b_r - r_base_r)
                dy = abs(b_c - r_base_c)
                
                # Mandatory alignment moves
                align_moves = min(dx, dy)
                gap = max(dx, dy)
                
                # Extract heights of all OTHER pieces, sorted descending.
                # Admissible assumption: We assume these pieces are perfectly positioned 
                # to be merged without requiring extra walking distance.
                other_heights = sorted([h for r_r, r_c, h in red_data if (r_r, r_c) != (r_base_r, r_base_c)], reverse=True)
                
                # Option 0: Walk the gap using only base height
                best_tradeoff = max(0, gap - r_base_h)
                
                # Option K: Spend K actions to merge the K largest available pieces
                current_reach = r_base_h
                for k, h_other in enumerate(other_heights):
                    current_reach += h_other
                    cost_with_merges = (k + 1) + max(0, gap - current_reach)
                    if cost_with_merges < best_tradeoff:
                        best_tradeoff = cost_with_merges
                        
                total_moves = align_moves + best_tradeoff
                
                if total_moves < min_cost_for_b:
                    min_cost_for_b = total_moves
                    
            if min_cost_for_b > h_move:
                h_move = min_cost_for_b

        # Combine independent subgoals
        return h_grid + max(h_merge, h_move)

    
    

        
    def copy_board(board):
        return board.copy() 

    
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
    """
    def board_to_key(board):
        return tuple(
            sorted((coord, cell.color, cell.height) 
                    for coord, cell in board.items() 
                    if cell.color is not None)
        )
        """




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


    push_state(init)

    


    

    while priorityQueue:
        _, _, _, _,curr = heapq.heappop(priorityQueue)

        if len(curr.seq) > visited.get(curr.key, float('inf')):
            continue

        if not curr.blues:
            print(f"Visited states: {len(visited)}")
            print(render_board(curr.board, ansi=True))
            return curr.seq

        expand(curr)
        
    return None

    

























































