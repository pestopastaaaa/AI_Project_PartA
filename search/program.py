# COMP30024 Artificial Intelligence, Semester 1 2026
# Project Part A: Single Player Cascade

from .core import CellState, Coord, Direction, Action, MoveAction, EatAction, CascadeAction
from .utils import render_board
from collections import queue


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

    queue = queue.Queue()

    @dataclass(frozen=True)
    class State:
        board: dict[Coord, CellState]
        seq: list[Action]

    createInitialState(board)

    while(queue):
        curr = pop(queue)
        if(goaltest(curr) == True):
            return curr.seq
        
        exploreState(curr)

    return failure


    def createInitialState(board):
        initState = State(board, [])
        return initState

    def createState(board, action, seq):
        newState = State(board=state.board, seq=state.seq + [action])
        return newState
    
    #explore one states board completely, if there is red do all possible moves
    def exploreState(state):
        for r in range(BOARD_N):
            for c in range(BOARD_N):
                if(state.board[Coord(r,c)].colour == PlayerColor.RED):
                    applyMoves(state,Coord(r,c))

    def applyMoves(state, redCoord):
        move(state, redCoord)
        cascade(state, redCoord)

    def updateBoardMove(board, start, move):
        #this will have to be a copy of the board
        #if red
        if board[start].color == board[move.coord]:
            newHeight = board[start].height + board[move.coord].height
            board[move.coord].color = board[start].color
            board[move.coord].height = newHeight
        elif board[move.coord].is_empty:
            board[move.coord].color = board[start].color
            board[move.coord].height = board[start].height
        elif board[start].color == board[move.coord]: #if its blue DODODO
            if board[start].color > board[move.coord]:#only do if bigger than the dude
    


        #delete color and height of start
        board[start].color = None
        board[start].height = 0
        #return new board
        return board



def move(state, redCoord):
        start = redCoord
        #shouldn't change state board, just copy it

        #move = None
        #in case move isn't defined or smth, but obviously it will tho, UNLESS it's surronded by enemy, can you suicide?

        for direction in Direction:
            try:
                move = MoveAction(start, direction)
                if state.board.(move.coord) #check blue guy
                board = updateBoardMove(state.board.copy(), start, move)
                createState(board, move, state.seq.copy())
            
            except ValueError:
                continue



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
         #check if we can do this casecade for all possible moves



    

    # Here we're returning "hardcoded" actions as an example of the expected
    # output format. Of course, you should instead return the result of your
    # search algorithm. Remember: if no solution is possible for a given input,
    # return `None` instead of a list.
    return [
        MoveAction(Coord(3, 3), Direction.Down),
        EatAction(Coord(4, 3), Direction.Down),
    ]
