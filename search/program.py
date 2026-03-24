# COMP30024 Artificial Intelligence, Semester 1 2026
# Project Part A: Single Player Cascade
from .core import *
from .core import CellState, Coord, Direction, Action, MoveAction, EatAction, CascadeAction, PlayerColor
from .utils import render_board
from queue import Queue
from dataclasses import dataclass
from typing import Union
import time



def search(
    board: dict[Coord, CellState]
) -> list[Action] | None:
    start_time = time.time()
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

    queue = Queue()
    #need to create a set so we don't revisit already visited states
    visited = set()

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
        for coord, cell in list(state.board.items()):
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
        
    def get_action(start_cell, target_cell, start, direction):
        #move into empty cell
        if target_cell is None or target_cell.is_empty:
            return MoveAction(start, direction)
        #merge same colour (still move)
        if target_cell.color == start_cell.color:
            return MoveAction(start, direction)
        #enemy cell
        if target_cell.color != start_cell.color:
            if start_cell.height >= target_cell.height:
                return EatAction(start, direction)
            else:
                return None

        return None
    
    def copy_board(board):
        #curly braces for dict
        return {
            coord: CellState(cell.color, cell.height)
            for coord, cell in board.items()
        }
    
    def move(state, redCoord):
        start = redCoord
        print(f"\nTrying moves from {redCoord}") #DEBUG
        for direction in Direction:
            print(f"  Direction: {direction}") #DEBUG
            print(f"Visited size: {len(visited)}")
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
                        action = get_action(start_cell, target_cell, start, direction)
                        #skip invalid moves
                        if action is None:
                            continue
                        
                        board = updateBoardMove(copy_board(state.board), start, target.coord)
                        newState = createState(board, action, state.seq.copy())
                        board_key = board_to_key(newState.board)
                        if board_key not in visited:
                            visited.add(board_key)
                            queue.put(newState)
                            print("➕ Added new state to queue")
                            print(render_board(newState.board, ansi=True))
                        else:
                            print("⏭️ Duplicate detected")
                            print(render_board(newState.board, ansi=True))

                    except ValueError:
                        pass

                else:
                    print(f"    Valid MOVE from {start} -> {target.coord}")
                    action = get_action(start_cell, target_cell, start, direction)

                    #Skip invalid moves 
                    if action is None:
                        continue

                    board = updateBoardMove(copy_board(state.board), start, target.coord)
                    newState = createState(board, action, state.seq.copy())
                    board_key = board_to_key(newState.board)
                    if board_key not in visited:
                        visited.add(board_key)
                        queue.put(newState)
                        print("➕ Added new state to queue") #DEBUG
                        print(render_board(newState.board, ansi=True))
                    else:
                        print("⏭️ Duplicate detected")
                        print(render_board(newState.board, ansi=True)) #DEBUG

            except ValueError:
                continue

    def applyMoves(state, redCoord):
        #move also handles eat
        #move(state, redCoord)
        #avoid unecessary cascade checks 
        cell = state.board.get(redCoord)
        if cell is not None and cell.color == PlayerColor.RED and cell.height >= 2:
        #if state.board[redCoord].height >= 2:
            cascade(state, redCoord)
        
        #move also handles eat
        move(state, redCoord)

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
        key = []
        for r in range(8):
            for c in range(8):
                coord = Coord(r,c)
                cell= board.get(coord, CellState(None, 0))
                key.append((coord, cell.color, cell.height))
        return tuple(key)
    
    """"
    def canPush(board, start, direction):
        curr = start
        while curr in board and board[curr].color is not None:
            curr = curr + direction
        # ❗ if we fall off → cannot push
        return curr in board
        """
    
    def cascade(state, redCoord ,priorityQueue, visited, count):
        height = state.board[redCoord].height
        if height < 2:
            return 
        for direction in Direction:
            newBoard = state.board.copy()
            newBoard.board[redCoord] = CellState(None, 0)
            #repeatedly add the tokens, if there is a stack(or stack chain) in the way push it by one before placing the new block
            for i in range(1, height + 1):
                try: 
                    path = redCoord + (direction * i)

                    if path in newBoard and newBoard[path].is_stack:
                        pushStacks(newBoard, path, direction)


                    newBoard[path] = CellState(PlayerColor.RED, 1)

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
    """
    
    def canPush(board, start, direction):
        curr = start

        while True:
            try:
                next_coord = curr + direction  # may raise ValueError if off-board
            except ValueError:
                return False  # cannot push off board

            if next_coord not in board:
                return False  # outside board

            if board[next_coord].color is None:
                return True  # found space → push is possible

            curr = next_coord
    

    def cascade(state, redCoord):
        height = state.board[redCoord].height
        if height < 2:
            return
        
        for direction in Direction:
            originalBoard = copy_board(state.board)
            newBoard = copy_board(state.board)
            newBoard[redCoord] = CellState(None, 0)
            #repeatedly add the tokens, if there is a stack(or stack chain) in the way push it by one before placing the new block
            path = redCoord
            #valid = True

            for i in range(height):
                try:
                    path = path + direction # move 1 step each time
                except ValueError:
                    #valid = False
                    break

                # If path not in board, token falls off
                if path not in newBoard:
                    continue

                #cell = newBoard.get(path)

                #if cell is None:
                    #valid = False
                    #break

                original_cell = originalBoard.get(path)
                
                if original_cell is not None and original_cell.color is not None:
                    pushStacks(newBoard, path, direction)
                    
                    #if not canPush(newBoard, path, direction):
                        #valid = False
                        #break

                newBoard[path] = CellState(PlayerColor.RED, 1)
            
            #if not valid:
                #continue

            #CREATING the new action and state and adding it to the queue
            action = CascadeAction(redCoord, direction)
            newState = createState(newBoard, action, state.seq.copy())
            #checking unique 
            #board_key = tuple(sorted(newBoard.items()))
            #change board_to_key name
            board_key = board_to_key(newState.board)
            if board_key not in visited:
                visited.add(board_key)
                queue.put(newState)
                



            
    

    
    def cascade(state, redCoord):
        height = state.board[redCoord].height
        if height < 2:
            return 
        
        for direction in Direction:
            newBoard = copy_board(state.board)
            newBoard[redCoord] = CellState(None, 0)
            #repeatedly add the tokens, if there is a stack(or stack chain) in the way push it by one before placing the new block
            path = redCoord
            

            for i in range(1, height + 1):
                try:
                    path = path + direction # move 1 step each time
                    cell = newBoard.get(path)

                    if cell is None:
                        continue

                    if cell.color is None :
                        newBoard[path] = CellState(PlayerColor.RED, 1)
                    else:
                        pushStacks(newBoard, path, direction)
                        newBoard[path] = CellState(PlayerColor.RED, 1)


                except ValueError:
                    continue

            #CREATING the new action and state and adding it to the queue
            action = CascadeAction(redCoord, direction)
            newState = createState(newBoard, action, state.seq.copy())
            #checking unique 
            #board_key = tuple(sorted(newBoard.items()))
            board_key = board_to_key(newState.board)
            if board_key not in visited:
                visited.add(board_key)
                queue.put(newState)
        
    
    def pushStacks(newBoard, landingCoord, direction):
        #find chain (touching stacks) need to reverse push them to avoid overwrite
        curr = landingCoord
        chain = []

        # build chain until we hit empty cell or edge
        while True:
            if curr not in newBoard:
                break
            cell = newBoard[curr]
            if cell.color is None:
                break
            chain.append(curr)
            try:
                curr = curr + direction
            except ValueError:
                break  # reached edge

        #build chain
        

        while curr in newBoard and newBoard[curr].color is not None: 
            chain.append(curr)
            try:
                curr = curr + direction
            except ValueError:
                break
                

        
        #handle chain movement 

        for coord in reversed(chain):
            CellStateToMove = newBoard[coord]
            newBoard[coord] = CellState(None,0)
            try: 
                target = coord + direction
                #if target in newBoard:
                    #newBoard[target] = CellStateToMove
            except ValueError:
                continue 
            if target not in newBoard:
                continue
            target_cell = newBoard.get(target)
            if target_cell is not None and target_cell.color is not None:
                pushStacks(newBoard, target, direction)
            newBoard[target] = CellStateToMove
    """
    
    #MAIN SEARCH LOGIC STARTS HERE !

    init = createInitialState(board)
    init_key = tuple(sorted((coord, cell.color, cell.height) for coord, cell in board.items()))
    visited.add(init_key)
    print("Pushing initial state to queue") #DEBUG
    queue.put(init)

    #DEBUG
    print("=== INITIAL BOARD ===")
    print(render_board(board, ansi=True))

    while not queue.empty():
        curr = queue.get()
        print("\n=== POPPED STATE ===") #DEBUG
        print(f"Sequence length: {len(curr.seq)}") #DEBUG
        print(render_board(curr.board, ansi=True)) #DEBUG
        if is_goal(curr.board):
            end_time = time.time()
            print(f"⏱️ Time taken: {end_time - start_time:.4f}s")
            print("✅ GOAL FOUND!")
            print(render_board(curr.board, ansi=True))
            print(render_board(init.board, ansi=True))
            return curr.seq
        exploreState(curr)

    return None

