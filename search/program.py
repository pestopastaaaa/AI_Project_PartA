# COMP30024 Artificial Intelligence, Semester 1 2026
# Project Part A: Single Player Cascade
from .core import *
from .core import CellState, Coord, Direction, Action, MoveAction, EatAction, CascadeAction, PlayerColor
from .utils import render_board
from queue import Queue
from dataclasses import dataclass
from typing import Union
import heapq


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
    def exploreState(state):
        print("\nExploring state...")
        for coord, cell in state.board.items():
            if cell.color == PlayerColor.RED:
                print(f"  Found RED at {coord} height={cell.height}")
                applyMoves(state, coord)
    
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
        

    priorityQueue = []
    visited = set()
    
    count = 0 


    init = createInitialState(board)
    init_key = tuple(sorted((coord, cell.color, cell.height) for coord, cell in board.items()))


    h = minAxialDistance(board) + 0
    heapq.heappush(priorityQueue, (h, count, init))

    #need to create a set so we don't revisit already visited states UPDATE: now we only keep the BEST KNOWN STATE, if there is same state but shorter g then we gogogogo replace
    visited = set()


    #MAIN SEARCH LOGIC STARTS HERE !

    
    visited.add(init_key)
    print("Pushing initial state to queue") #DEBUG
    queue.put(init)


    while priorityQueue:
        f, 

        print("\n=== POPPED STATE ===") #DEBUG
        print(f"Sequence length: {len(curr.seq)}") #DEBUG
        print(render_board(curr.board, ansi=True)) #DEBUG


        if is_goal(curr.board):
            print("✅ GOAL FOUND!")
            print(render_board(curr.board, ansi=True))
            return curr.seq
        exploreState(curr)


        #TODOADD PUT ALL EXPLORE LOGIC HERE ie. only MINHEAP gets to decide if we explore 

    return None






        
    def get_action(start_cell, target_cell, start, direction):
        if target_cell is None:
            return MoveAction(start, direction)
        elif target_cell.color == start_cell.color:
            return MoveAction(start, direction)
        elif start_cell.height >= target_cell.height:
            return EatAction(start, direction)
        else:
            return None
    
    def copy_board(board):
        return {
            coord: CellState(cell.color, cell.height)
            for coord, cell in board.items()
        }
    
    def move(state, redCoord):
        start = redCoord
        print(f"\nTrying moves from {redCoord}") #DEBUG
        for direction in Direction:
            print(f"  Direction: {direction}") #DEBUG
            try:
                move = MoveAction(start, direction)
                #target_coord = move.coord + move.direction
                target = Target.from_move(move)
                print(f"target coord = {target.coord} and start coord is = {start}") #DEBUG
                #can access target_coord by target.coord

                target_cell = state.board.get(target.coord)
                start_cell = state.board[start]

                if(target_cell is not None and target_cell.color is not None and target_cell.color == PlayerColor.BLUE and start_cell.height >= target_cell.height):
                    try:
                        move = EatAction(start, direction)
                        target = Target.from_move(move)
                        print(f"eaten coord = {target.coord} and starting coord is = {start}")
                        print(f"    EAT move from {start} -> {target.coord}")
                        board = updateBoardMove(copy_board(state.board), start, target.coord)
                        action = get_action(start_cell, target_cell, start, direction)
                        newState = createState(board, action, state.seq.copy())
                        board_key = board_to_key(newState.board)
                        if board_key not in visited:
                            visited.add(board_key)
                            queue.put(newState)
                            print("➕ Added new state to queue")
                        else:
                            print("⏭️ Skipped duplicate state")

                    except ValueError:
                        pass

                else:
                    print(f"    Valid MOVE from {start} -> {target.coord}")
                    board = updateBoardMove(copy_board(state.board), start, target.coord)
                    action = get_action(start_cell, target_cell, start, direction)
                    newState = createState(board, action, state.seq.copy())
                    board_key = board_to_key(newState.board)
                    if board_key not in visited:
                        visited.add(board_key)
                        queue.put(newState)
                        print("➕ Added new state to queue") #DEBUG
                    else:
                        print("⏭️ Skipped duplicate state") #DEBUG

            except ValueError:
                continue

    def applyMoves(state, redCoord):
        #move also handles eat
        move(state, redCoord)
        #cascade(state, redCoord) TO-DO

    def updateBoardMove(board, start, target):
        print(f"\nUpdating board: {start} -> {target}") #DEBUG
        start_cell = board[start]
        target_cell = board.get(target) 

        if target_cell is None or target_cell.is_empty:
            board[target] = CellState(start_cell.color, start_cell.height)
            
        #If target is the same colour as start, we want to merge
        elif start_cell.color == target_cell.color:
            newHeight = start_cell.height + target_cell.height
            board[target] = CellState(start_cell.color, newHeight)

        elif target_cell.color != start_cell.color:
            if (start_cell.height >= target_cell.height):
                board[target] = CellState(start_cell.color, start_cell.height)
            else:
                return board
            
        board[start] = CellState(None, 0)
        return board
    
    # the goal is having no blue pieces left
    def is_goal(board):
        for cell in board.values():
            if cell.color == PlayerColor.BLUE:
                return False
        return True
    
    def board_to_key(board):
        return tuple(
            sorted((coord, cell.color, cell.height) for coord, cell in board.items())
        )
    

def cascade(state, redCoord):
    height = state.board[redCoord].height
    if height < 2:
        return 
    for direction in Direction:
        newBoard = state.board.copy()
        newBoard.board[redCoord] = CellState(None, 0)
        #repeatedly add the tokens, if there is a stack(or stack chain) in the way push it by one before placing the new block
        for i in range(1, height + 1):
            try path = redCoord + (direction * i):
                if newBoard.path = empty
                    newBoard[path] = CellState(RED, 1)
                else 
                    pushStacks(newBoard, path, direction)
            except ValueError:
                continue 
#CREATING the new action and state and adding it to the queue
        action = CascadeAction(redCoord, direction)
        newState = createState(newBoard, action, state.seq)
        #checking unique 
        board_key = tuple(sorted(newBoard.items()))
        if board_key not in visited:
            visited.add(board_key)
            queue.add(newState)

def pushStacks(newBoard, landingCoord, direction):
        #find chain (touching stacks) need to reverse push them to avoid overwrite
        curr = landingCoord
        chain = []
        while newBoard[curr].is_stack:  
            chain.append(curr)
            try:
                curr = curr + direction
            except ValueError:
                break
        #handle chain movement 
        chain.reverse()
        for coord in chain:
            CellStateToMove = newBoard[coord]
            newBoard[coord] = CellState(None,0)
            try: 
                target = coord + direction
                newBoard[target] = CellStateToMove
            except ValueError:
                continue

def axialDistance(ACoord, BCoord) {
    return (abs(a.r - b.r) + abs(a.c - b.c) + abs(a.r + a.c - b.c - b.c)) // 2
}

def minAxialDistance(board) {
    redCoords = []
    blueCoords = []

    for coord, cell in board.items():
        if cell.color == PlayerColor.RED:
            redCoords.append(coord)
        if cell.color == PlayerColor.BLUE:
            blueCoords.append(coord)
             

    #now we find min distance from any red to blue
    minDist = float('inf')

    for r in redCoords:
        for b in blueCoords:
            distance = axialDistance(r,b)

            if d < minDist:
                minDist = d
    
    return minDist
            
}