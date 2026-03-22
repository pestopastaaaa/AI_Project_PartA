# COMP30024 Artificial Intelligence, Semester 1 2026
# Project Part A: Single Player Cascade
from .core import *
from .core import CellState, Coord, Direction, Action, MoveAction, EatAction, CascadeAction, PlayerColor
from .utils import render_board
from queue import Queue
from dataclasses import dataclass
from typing import Union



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

    queue = Queue()
    #need to create a set so we don't revisit already visited states
    visited = set()

    #@dataclass(frozen=True)
    class State:
        def __init__(self, board, seq):
            self.board = board
            self.seq = seq
        #board: dict[Coord, CellState]
        #seq: list[Action]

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
        #The range() function generates a sequence of numbers up to (but not including) the stop value
        #for r in range(BOARD_N):
        #for r in range(1, BOARD_N + 1):
            #for c in range(BOARD_N):
            #for c in range(1, BOARD_N + 1):
                #below is wrong because PlayerColor.RED will give PlayerColor.RED, we need to access value
                # so PlayerColor.RED.name = RED
                # or we can use value because RED has value 0 and BLUE has value 1
                #coord = Coord(r,c) # this checks if it even exists
                #if(state.board[Coord(r,c)].color.value == PlayerColor.RED.value):
                #if(state.board[coord].color.value == PlayerColor.RED.value):
                    #applyMoves(state,coord)
    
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

    #we need to go through the entire board
    # and populate it with cellstate and colour
    # even if its empty
    # or we need to check if target cell is empty or not first
    # probs better

    def get_action(start_cell, target_cell, start, direction):
        if target_cell.is_empty:
            return MoveAction(start, direction)
        elif target_cell.color == start_cell.color:
            return MoveAction(start, direction)
        elif start_cell.height >= target_cell.height:
            return EatAction(start, direction)
        else:
            return None

    
    def move(state, redCoord):
        start = redCoord
        print(f"\nTrying moves from {redCoord}")
            #shouldn't change state board, just copy it

            #move = None
            #in case move isn't defined or smth, but obviously it will tho, UNLESS it's surronded by enemy, can you suicide?

        for direction in Direction:
            print(f"  Direction: {direction}")
            try:
                move = MoveAction(start, direction)
                #print(f"moved coord = {move.coord} and starting coord is = {start}")
                #oh brother, move is just the same as the start coord :( FUCKKKKK
                # so we need to create
                target_coord = move.coord + move.direction
                print(f"target coord = {target_coord} and start coord is = {start}")
                #print(f"target coord = {target_coord}")
                target = Target.from_move(move)

                #check attacker height >= target height, so we eat

                target_cell = state.board.get(target_coord, CellState(None, 0))
                #if the cell exists:
                    #it will give CellState(PlayerColor.BLUE, 2) or smth, whatever there is

                #if the cell doesn't exist, so it's empty:
                    #it will give CellState(None, 0), which is an empty cell, with no colour and no height


                #even empty cells have height = 0 value
                #target_cell = state.board.get(target_coord)
                start_cell = state.board[start]


                #if the target cell is not empty and the start cell's height is
                #greater than or equal to target height
                #then we EAT(only if target cell is not same colour as us) otherwise we merge which is a MOVE
                # this if statement make no sense BRUH
                # cus obviously target_cell.height = 0 and the start cell's height will always be greater than 0
                # it'll always just 0 and 1 which is False
                # actually no it's not, it's pretty valid, but likeeee why is there move logic her
                # its not checking colour, just height
                if (target_cell.height and (state.board[start].height >= target_cell.height)):
                    try:
                        move = EatAction(start, direction)
                        target = Target.from_move(move)
                        target_coord = move.coord + move.direction

                        print(f"eaten coord = {target_coord} and starting coord is = {start}")
                        #can it eat itself through EatAction?
                        print(f"    EAT move from {start} -> {target_coord}")
                        board = updateBoardMove(state.board.copy(), start, target_coord)
                        action = get_action(start_cell, target_cell, start, direction)

                        #newState = createState(board, move, state.seq.copy())
                        newState = createState(board, action, state.seq.copy())

                        board_key = tuple(sorted(newState.board.items()))
                        if board_key not in visited:
                            queue.put(newState)
                            print("➕ Added new state to queue")
                        else:
                            print("⏭️ Skipped duplicate state")

                    except ValueError:
                        pass

                #check blue guy if its bigger than dont create the new board DODODODODODODODOODO
                #target cell is empty or the start_cell's height is less than the target_cell's height
                else:
                    print(f"    Valid MOVE from {start} -> {target_coord}")
                    board = updateBoardMove(state.board.copy(), start, target_coord)
                    #newState = createState(board, move, state.seq.copy())
                    action = get_action(start_cell, target_cell, start, direction)
                    newState = createState(board, action, state.seq.copy())
                    board_key = tuple(sorted(newState.board.items()))
                    if board_key not in visited:
                        queue.put(newState)
                        print("➕ Added new state to queue")
                    else:
                        print("⏭️ Skipped duplicate state")

            except ValueError:
                continue

    def applyMoves(state, redCoord):
        move(state, redCoord)
        #cascade(state, redCoord)

    def updateBoardMove(board, start, target):
        #this will have to be a copy of the board
        print(f"\nUpdating board: {start} -> {target}")
        
        
        start_cell = board[start]
        #target cell could be None if it's empty
        target_cell = board.get(target) 
        #.get() is for when you're unclear if a key is present in the dict
        # returns a value if key exists
        # if not, then returns None
        # prevents KeyError
        #lowkey should i change all the [] to .get()?

        # If target is empty: 
        #.is_empty is a method in the CellState class
        if target_cell is None or target_cell.is_empty:
            board[target] = CellState(start_cell.color, start_cell.height)
            
        #If target is the same colour as start, we want to merge
        elif start_cell.color == target_cell.color:
            newHeight = start_cell.height + target_cell.height
            board[target] = CellState(start_cell.color, newHeight)
            #board[move.coord].color = board[start].color
            #board[move.coord].height = newHeight
        #need to check if its empty first, otherwise gives errors for checking color and height of empty cell
        #elif board[target].is_empty:
            #board[target] = CellState(board[start].color, board[start].height)
            #board[move.coord].color = board[start].color
            #board[move.coord].height = board[start].height
        # If target is enemy colour and we only do this if we are taller or equal to
        #elif (board[target].color.value): #if its blue DODODO board[move.coord].colour.value == PlayerColour.BLUE.value # or just do if (board[move.coord].colour.value) which will only be evaluated if its BLUE cus its 1
        elif target_cell.color != start_cell.color:
            if (start_cell.height >= target_cell.height):#only do if bigger than the dude
                board[target] = CellState(start_cell.color, start_cell.height)
            else:
                # we can't move if enemy is bigger than us, so we return the old board
                return board
            #do we continue or return board?
                #board[move.coord].color = board[start].color
                #board[move.coord].height = board[start].height

                #is this returning a new board instance or the old one. 
                #this is returning a new board instance


        #delete color and height of start cell
        #board[start].color = None, can't mutate like this for frozen data class 

        board[start] = CellState(None, 0)
        #board[start].height = 0
        #return new board
        return board
    
    #lowkey don't even need this cus we don't need a goaltest board
    """"
    def parse_input(input: str) -> dict[Coord, CellState]:

        state = {}

        try:
            for r, line in enumerate(input.strip().split("\n")):
                if line.startswith("#") or line.strip() == "":
                    continue
                for c, cell_str in enumerate(line.split(",")):
                    cell_str = cell_str.strip()
                    if cell_str == "":
                        continue
                    if cell_str[0] in ("R", "r"):
                        color = PlayerColor.RED
                    elif cell_str[0] in ("B", "b"):
                        color = PlayerColor.BLUE
                    else:
                        continue
                    height = int(cell_str[1:])
                    state[Coord(r, c)] = CellState(color, height)

            return state

        except Exception as e:
            print(f"Error parsing input: {e}")
            exit(1)
        """
    
    # the goal shouldn't be having the same as the goal board
    # the goal is having no blue pieces left
    def is_goal(board):
        for cell in board.values():
            if cell.color == PlayerColor.BLUE:
                return False
        return True
    


    #createInitialState(board)
    #add this initial state into queue
    #DEBUG

    init = createInitialState(board)
    print("Pushing initial state to queue")
    queue.put(init)
    
    #actual
    #queue.put(createInitialState(board))

    """ from queue import Queue
        q = Queue()
        q.put(item) = add an item, enqueue
        q.get() = remove and return item from queue item = pop = dequeue
        """
    # I guess I'll just create CSV for the goal 
    #should delete all this goal test board nonsense
    """"
    with open('test-sol1.csv', 'r') as goalfile:
        goalcsv = goalfile.read()
    goalboard = parse_input(goalcsv)
    goaltest = createInitialState(goalboard)
    """


    #DEBUG
    print("=== INITIAL BOARD ===")
    print(render_board(board, ansi=True))



    #Queue is always truth even when empty
    #while(queue):
    while not queue.empty():
        curr = queue.get()

        if curr in visited:
            continue

        visited.add(curr)
        print("\n=== POPPED STATE ===")
        print(f"Sequence length: {len(curr.seq)}")
        print(render_board(curr.board, ansi=True))
        #print(render_board(goaltest.board, ansi=True))
        #we don't even have a function to find the goaltest 
        #we check if curr's board is the same as goaltest's board
        #if(goaltest.board == curr.board):
        if is_goal(curr.board):
        #if(goaltest(curr) == True):
            print("✅ GOAL FOUND!")
            print(render_board(curr.board, ansi=True))
            #don't need to print sequence, cus main does it for us
            #just for debugging i guess
            #print(f"Sequence: {curr.seq}")
            return curr.seq

        
        exploreState(curr)


    return None #this means failure we return






""""
        try:
            #move right
            #update board with move's coord and direction
            #createState(board, action)
            move = MoveAction(start, Direction.Right)
            board = updateBoardMove(state.board.copy(), start, move)
            createState(board, move, state.seq.copy())


        except ValueError:
            pass

        try:
            #move left
            #update board with move's coord and direction
            #createState(board, action)
            move = MoveAction(start, Direction.Left)
            board = updateBoardMove(state.board.copy(), start, move)
            createState(board, move, state.seq.copy())
        except ValueError:
            pass

        try:
            #move up
            #update board with move's coord and direction
            #createState(board, action)
            move = MoveAction(start, Direction.Up)
            board = updateBoardMove(state.board.copy(), start, move)
            createState(board, move, state.seq.copy())
        except ValueError:
            pass

        try:
            #move down
            #update board with move's coord and direction
            #createState(board, action)
            move = MoveAction(start, Direction.Down)
            board = updateBoardMove(state.board.copy(), start, move)
            createState(board, move, state.seq.copy())
        except ValueError:
            pass


        move = Direction.Right
        dest = 
        
        #check if we can do this move for all possible moves
            #do the move logic, update the as a new board, HARD PART CHECKING LOGIC + UPDATING LOGIC
                #createState 
                    #add to the original queue WHERE WE PUT IT IS GONNA BE OUR SEARCH METHOD
            coord + Direction.up
        """

def cascade(state):
    pass
     #check if we can do this casecade for all possible moves





