# ⚡ Your Tron bot — last bot driving wins! (rules & hints: see README.md)
from arena.tron import State, log


def get_move(state: State) -> str:
    # Plan: go straight until that's dangerous, then dodge.
    for move in ["straight", "left", "right"]:
        if state.is_safe(move):
            return move
    log("I'm boxed in!")
    return "straight"
