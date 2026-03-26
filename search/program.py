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

    def createInitialState(board):
        initState = State(board=board, seq=[])
        return initState
    
    def createState(board, action, seq):
        newState = State(board=board, seq=seq + [action])
        return newState
    
    
    

    
    #explore one states board completely, if there is red do all possible moves
    def exploreState(state, priorityQueue, visited, count):
        red_pieces = sorted(
            [coord for coord, cell in state.board.items()
            if cell.color == PlayerColor.RED],
            key=lambda c: (c.r, c.c)
        )

        #  PHASE 1: CASCADE FIRST
        for coord in red_pieces:
            cascade(state, coord, priorityQueue, visited, count)

        #  PHASE 2: EAT
        for coord in red_pieces:
            move(state, coord, priorityQueue, visited, count)

        #  NO special "eat only" early return anymore
        



    """"
    def exploreState(state, priorityQueue, visited, count):
        red_pieces = [
            coord for coord, cell in state.board.items()
            if cell.color == PlayerColor.RED
        ]

        red_pieces = sorted(red_pieces, key=lambda c: (c.r, c.c))

        # PHASE 1: try ALL EAT moves
        did_any_eat = False
        for coord in red_pieces:
            did_eat = move(state, coord, priorityQueue, visited, count)
            if did_eat:
                did_any_eat = True



        # PHASE 2: allow normal moves
        for coord in red_pieces:
            move(state, coord, priorityQueue, visited, count)

        # PHASE 3: allow cascade LAST
        for coord in red_pieces:
            cascade(state, coord, priorityQueue, visited, count)
            """



    """
    def exploreState(state, priorityQueue, visited, count):
        #print("\nExploring state...")
        for coord, cell in sorted(state.board.items(), key=lambda x: (x[0].r, x[0].c)):
            if cell.color == PlayerColor.RED:
                
                move(state, coord, priorityQueue, visited, count)
                cascade(state, coord, priorityQueue, visited, count)
    """
                
    # the goal is having no blue pieces left
    def is_goal(board):
        for cell in board.values():
            if cell.color == PlayerColor.BLUE:
                return False
        return True
    
    




    #calculates manhattan distance
    def manDistance(a,b):
        return abs(a.r - b.r) + abs(a.c - b.c)
    
    #calculate a pieces minimum distance from edge of board
    def dist_to_edge(a):
        return min(a.r, 7 - a.r, a.c, 7 - a.c)
    
    #

    #goes through the board and finds axial distance between red and blue coords
    #returns the smallest axial distance on the board bw red and blue piece

    def minManDistance(board):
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
        
        #precompute values
        k = len(blueCoords) # no. of blue stacks
        T = sum(h for _, h in blueCoords) # total blue tokens
        H_max = max((h for _, h in redCoords), default = 1)

        # h1 = number of stacks
        h1 = k

        # h2 = token / cascade bound
        h2 = math.ceil(T / H_max)

        # h3, h4, h5, h6
        h3 = 0
        h4 = 0
        h5 = 0
        h6 = 0 # max over blues

        for b_coord, b_height in blueCoords:

            #distance to closest red
            if redCoords:
                d_r = min(manDistance(b_coord, r_coord) for r_coord, _ in redCoords)
            else:
                d_r = 0 # shouldn't happen in valid states
            
            #distance to edge
            d_e = dist_to_edge(b_coord)

            # h3
            h3 += max(1, d_r)

            #h4
            h4 += max(
                1, 
                d_r - 1,
                d_e - H_max + 1
            )

            #h5
            h5 += max(1, b_height - H_max)

            #h6
            h6 = max(h6, d_r)

        
        #final combined heuristic

        return max(h1, h2, h3, h4, h5, h6)

    """"
        total = 0

        for b_coord, b_height in blueCoords:
            best = float('inf')

            for r_coord, r_height in redCoords:
                distance = manDistance(r_coord,b_coord)

                cost = distance

                if r_height < b_height:
                    cost += (b_height - r_height)
                
                best = min(best, cost)
                

            total += best


        return total
        """



                #if red can't eat blue yet, we punish them 😈
                #height deficit - how many merges we need 
                #height_gap = max(0, b_height - r_height)
                #if r_height < b_height:
                    #distance += (b_height - r_height) 


                #cascade
    """"
                if r_coord.r == b_coord.r or r_coord.c == b_coord.c:
                    cascade_cost = 1
                else:
                    cascade_cost = float('inf')
                
                cost = min(distance + height_gap, cascade_cost + height_gap)
                
                best = min(best, cost)
            
            total  += best
        
        return total 
            """


    def action_priority(action):
        if isinstance(action, CascadeAction):
            return 0   # BEST
        elif isinstance(action, EatAction):
            return 1
        elif isinstance(action, MoveAction):
            return 2   # WORST
        return 3
    
    
    #gets the action the put into the State for the seq 
    def get_action(start_cell, target_cell, start, direction):
        if target_cell is None:
            return MoveAction(start, direction)
        elif target_cell.color == start_cell.color:
            return MoveAction(start, direction)
        elif start_cell.height >= target_cell.height:
            return EatAction(start, direction)
        else:
            return None

    #sorry i did write this :(, it's curly brackets cus smth abt a dict
    def copy_board(board):
        return{
            coord: CellState(cell.color, cell.height)
            for coord, cell in board.items()
        }
        
    

    def move(state, redCoord, priorityQueue, visited, count):

        start = redCoord

        #print(f"\nTrying moves from {redCoord}") #DEBUG
        for direction in Direction:
            #print(f"  Direction: {direction}") #DEBUG
            try:
                move = MoveAction(start, direction)
                #target_coord = move.coord + move.direction
                target = Target.from_move(move)
                #print(f"target coord = {target.coord} and start coord is = {start}") #DEBUG
                #can access target_coord by target.coord

                target_cell = state.board.get(target.coord)
                start_cell = state.board[start]

                if(target_cell is not None and target_cell.color is not None and target_cell.color == PlayerColor.BLUE and start_cell.height >= target_cell.height):
                    try:
                        move = EatAction(start, direction)
                        target = Target.from_move(move)
                        #print(f"eaten coord = {target.coord} and starting coord is = {start}")
                        #print(f"    EAT move from {start} -> {target.coord}")
                        board = updateBoardMove(copy_board(state.board), start, target.coord)
                        action = get_action(start_cell, target_cell, start, direction)
                        newState = createState(board, action, state.seq.copy())
                        board_key = board_to_key(newState.board)    

                        
                        if board_key not in visited or len(newState.seq) < visited[board_key]:
                            visited[board_key] = len(newState.seq)
                            priority = len(newState.seq) + minManDistance(newState.board)
                            count[0] += 1
                            heapq.heappush(priorityQueue, (
                                priority, 
                                action_priority(newState.seq[-1]) if newState.seq else 0,
                                len(newState.seq),
                                count[0], 
                                newState))
                            #print("➕ Added new state to queue")
                        #else:
                            #print("⏭️ Skipped duplicate state")

                    except ValueError:
                        pass

                else:
                    #print(f"    Valid MOVE from {start} -> {target.coord}")
                    board = updateBoardMove(copy_board(state.board), start, target.coord)
                    action = get_action(start_cell, target_cell, start, direction)
                    newState = createState(board, action, state.seq.copy())
                    board_key = board_to_key(newState.board)
                    
                    if board_key not in visited or len(newState.seq) < visited[board_key]:
                        visited[board_key] = len(newState.seq)
                        priority = len(newState.seq) + minManDistance(newState.board)
                        count[0] += 1
                        heapq.heappush(priorityQueue, (
                                priority, 
                                action_priority(newState.seq[-1]) if newState.seq else 0,
                                len(newState.seq),
                                count[0], 
                                newState))
                        #print("➕ Added new state to queue") #DEBUG
                    #else:

                        #print("⏭️ Skipped duplicate state") #DEBUG

            except ValueError:
                continue
        
        return count
    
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
            sorted((coord, cell.color, cell.height) for coord, cell in board.items() if cell.color is not None)
        )

    def cascade(state, redCoord ,priorityQueue, visited, count):
        height = state.board[redCoord].height
        if height < 2:  
            return 
        for direction in Direction:
            newBoard = copy_board(state.board)
            del newBoard[redCoord]
            #repeatedly add the tokens, if there is a stack(or stack chain) in the way push it by one before placing the new block
            path = redCoord
            for i in range(1, height + 1):
                try: 
                    path = path + direction

                    if path in newBoard and newBoard[path].is_stack:
                        pushStacks(newBoard, path, direction)

                    newBoard[path] = CellState(PlayerColor.RED, 1)

                except ValueError:
                    break  
                    
            #CREATING the new action and state and adding it to the queue
            action = CascadeAction(redCoord, direction)
            #newState = createState(newBoard, action, state.seq)
            newState = createState(newBoard, action, state.seq.copy())
            
            #checking unique 
            boardKey = board_to_key(newBoard)
            if boardKey not in visited or len(newState.seq) < visited[boardKey]:

                h = minManDistance(newBoard)
                f = len(newState.seq) + h
                visited[boardKey] = len(newState.seq)
     
                count[0] += 1 
                heapq.heappush(priorityQueue, (
                                f, 
                                action_priority(newState.seq[-1]) if newState.seq else 0,
                                len(newState.seq),
                                count[0], 
                                newState))
        

        return count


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
    
    
    #Target data class stores the coord and direction of where the piece has been moved 
    @dataclass
    class Target:
        coord : Coord
        direction : Direction

        @classmethod
        def from_move(cls, action : Union[MoveAction, EatAction]):
            return cls(
                coord = action.coord + action.direction,
                direction = action.direction
            )
        


    ### this is where the main queue logic and search logic is going ###

    priorityQueue = []
    visited = {}
    
    count = [0] 


    init = createInitialState(board)
    init_key = board_to_key(init.board)


    visited[init_key] = 0
    h = minManDistance(board) + 0
    #h = count_blue_clusters(board)

    #what would the action priority even be for an initial state? 
    #would it be 3, because that's what it returns if not eat, move or cascade 
    heapq.heappush(priorityQueue, 
        (h, 
         0,
         0,
         count[0], 
         init
    ))

    


    

    while priorityQueue:
        h, _, _, _, curr = heapq.heappop(priorityQueue)
        if is_goal(curr.board):


            print(f"Visited states: {len(visited)}")
            print(render_board(curr.board, ansi=True))
            return curr.seq
        
        exploreState(curr, priorityQueue, visited, count)
        



    print(f"count = {count[0]}")
    return None

    





























