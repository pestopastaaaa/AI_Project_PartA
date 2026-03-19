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

    def createState(state):
        #to do SOON
    
    #explore one states board completely, if there is red do all possible moves
    def exploreState(state):
        for r in range(BOARD_N):
            for c in range(BOARD_N):
                if(state.board[Coord(r,c)].colour == PlayerColor.RED):
                    applyMoves(state,Coord(r,c))

    def applyMoves(state, redCoord):
        move(state, redCoord)
        cascade(state, redCoord)
        eat(state, redCoord)

    def move(state, redCoord):
        start = redCoord
        move = Direction.Right
        dest = 
        
        #check if we can do this move for all possible moves
            #do the move logic, update the as a new board, HARD PART CHECKING LOGIC + UPDATING LOGIC
                #createState 
                    #add to the original queue WHERE WE PUT IT IS GONNA BE OUR SEARCH METHOD
            coord + Direction.up 

    def cascade(state):
         #check if we can do this casecade for all possible moves

    def eat(state):


    

    # Here we're returning "hardcoded" actions as an example of the expected
    # output format. Of course, you should instead return the result of your
    # search algorithm. Remember: if no solution is possible for a given input,
    # return `None` instead of a list.
    return [
        MoveAction(Coord(3, 3), Direction.Down),
        EatAction(Coord(4, 3), Direction.Down),
    ]
