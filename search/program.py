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
    """Loop-unrolled symmetry generator. Blisteringly fast."""
    # Create one stable list of pieces
    p = []
    for c in reds: p.append((c.r, c.c, 0, board_dict[c].height))
    for c in blues: p.append((c.r, c.c, 1, board_dict[c].height))
    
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
        #key = board_to_key(state.reds, state.blues, state.board)
        key = get_canonical_key(state.board, state.reds, state.blues)
        if key in visited and visited[key] <= cost:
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
    
    
    #

    #goes through the board and finds axial distance between red and blue coords
    #returns the smallest axial distance on the board bw red and blue piece




    def heuristic(board, reds, blues):
        
                 
        
        #if there are no blue pieces remaining -> that's our goal
        if not blues:
            return 0
        
        if not reds:
            return 9999
        
        red_data = [(r, board[r].height) for r in reds]
        blue_data = [(b, board[b].height) for b in blues]

        H_max_red = max(h for _, h in red_data)
        H_max_blue = max(h for _, h in blue_data)

        # 2. THE CASCADE REVELATION
        # We only MUST merge if we can't eat AND we can't cascade.
        must_merge = (H_max_red == 1 and H_max_blue >= 2)

        # Superpower 1: Dead-End Pruning
        if must_merge and len(reds) < 2:
            # If we must merge, but there's only 1 red piece left on the board... we lost.
            return 9999

        # Superpower 2: The Merge Bound
        merge_bound = 0
        if must_merge:
            red_list = list(reds)
            # The absolute minimum moves just to touch each other and become height 2
            merge_bound = min(manDistance(red_list[i], red_list[j]) 
                              for i in range(len(red_list)) 
                              for j in range(i+1, len(red_list)))

    


        
        max_bottleneck = 0


        for b_coord, _ in blue_data:
                best_reach_for_this_blue = 9999
                best_reach_for_this_blue = min(
                    max(1,manDistance(b_coord, r_coord) - r_h + 1)
                    for r_coord, r_h in red_data)

                if best_reach_for_this_blue > max_bottleneck:
                    max_bottleneck = best_reach_for_this_blue








        """"
        for b_coord, _ in blue_data:
                best_reach_for_this_blue = 9999
                best_reach_for_this_blue = min(
                    max(1,manDistance(b_coord, r_coord) - r_h + 1)
                    for r_coord, r_h in red_data)

                if best_reach_for_this_blue > max_bottleneck:
                    max_bottleneck = best_reach_for_this_blue
                    """


        # 3. The SAFE Unique Penalty (Using min instead of max)
        #u_r = len({b.r for b in blues})
        #u_c = len({b.c for b in blues})
        #unique_penalty = max(0, min(u_r, u_c) - 1)
        
        # We add 1 to the bottleneck ONLY if we are forced to merge to unlock our abilities
        #h_merge_penalty = 1 if must_merge else 0

        # 4. The Action Bound (The Physical Limit)
        # math.ceil(len(blues) / h_max_r)
        action_bound = (len(blues) + H_max_red - 1) // H_max_red

        return max(merge_bound, max_bottleneck, action_bound)

        #base_h = int(max_bottleneck) + h_merge_penalty + unique_penalty

        
        #return max(merge_bound, base_h, len(blues))  #unique_penalty
            

        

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
        if is_goal(curr):


            print(f"Visited states: {len(visited)}")
            print(render_board(curr.board, ansi=True))
            return curr.seq
        
        #curr_key = board_to_key(curr.reds, curr.blues, curr.board)
        canonical_key = get_canonical_key(curr.board, curr.reds, curr.blues)
        
        if len(curr.seq) > visited.get(canonical_key, float('inf')):
            continue
        
        expand(curr)
        
    return None

    

























































