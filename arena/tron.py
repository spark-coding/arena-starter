"""The Tron API your bot sees.

You write one function:

    from arena.tron import State, log

    def get_move(state: State) -> str:
        return "straight"   # or "left" or "right"

Every tick, every bot moves one square. Your trail becomes a wall.
Crash into anything (the edge, a trail, another bot) and you're out.
Last bot driving wins.
"""
from __future__ import annotations

from dataclasses import dataclass

#: The three moves your bot can return.
MOVES = ("straight", "left", "right")

# Headings, clockwise. "up" means toward the top of the screen.
HEADINGS = ("up", "right", "down", "left")
_DELTAS = {"up": (0, -1), "right": (1, 0), "down": (0, 1), "left": (-1, 0)}

_LOG_BUFFER: list[str] = []
_MAX_LOG_LINES = 200  # a runaway log()/print() loop can't balloon the match


def log(*things) -> None:
    """Write a message into the match log — it shows up in the replay viewer.

    You can log anything: text, numbers, lists...

        log("I feel boxed in! Open squares:", 12)
    """
    n = len(_LOG_BUFFER)
    if n >= _MAX_LOG_LINES:
        if n == _MAX_LOG_LINES:
            _LOG_BUFFER.append(
                f"… log stopped — more than {_MAX_LOG_LINES} lines this move "
                f"(are you calling log() or print() inside a loop?)")
        return
    _LOG_BUFFER.append(" ".join(str(t) for t in things))


def _drain_logs() -> list[str]:
    out = _LOG_BUFFER[:]
    _LOG_BUFFER.clear()
    return out


#: Curated field docs for the editor's fallback autocomplete (the real brain is
#: basedpyright reading this file's source, so these can't silently drift).
STATE_FIELDS = {
    "tick": "how many ticks the match has run",
    "width": "board width in squares",
    "height": "board height in squares",
    "you": "your bot — .x, .y, .heading, .alive",
    "others": "list of rival bots still driving",
    "walls": "set of every walled (x, y)",
}


def heading_after(heading: str, move: str) -> str:
    """The direction you'd be facing after a move.

    heading_after("up", "left") -> "left"
    """
    i = HEADINGS.index(heading)
    if move == "left":
        return HEADINGS[(i - 1) % 4]
    if move == "right":
        return HEADINGS[(i + 1) % 4]
    return heading


@dataclass
class Player:
    """One bot on the board (maybe you, maybe a rival)."""

    #: The bot's name, e.g. "space_greedy".
    name: str
    #: Where its head is right now: column, counted from 0 at the left.
    x: int
    #: Row, counted from 0 at the top.
    y: int
    #: Which way it's facing: "up", "down", "left" or "right".
    heading: str
    #: False once it has crashed.
    alive: bool


class State:
    """Everything your bot can see this tick. Type `state.` for ideas!"""

    def __init__(self, tick: int, width: int, height: int,
                 you: Player, others: list[Player], walls: set[tuple[int, int]]):
        #: How many ticks the match has run (starts at 0).
        self.tick = tick
        #: Board size in squares.
        self.width = width
        #: Board size in squares.
        self.height = height
        #: You! Your position and heading.
        self.you = you
        #: Every other bot still in the match.
        self.others = others
        #: Every square that is already a wall (all trails, all heads).
        #: A set of (x, y) pairs — don't modify it.
        self.walls: set[tuple[int, int]] = walls

    #: The three moves you can return, handy for loops:
    #: `for move in state.moves:`
    @property
    def moves(self):
        """("straight", "left", "right")"""
        return MOVES

    def is_inside(self, x: int, y: int) -> bool:
        """True if the square (x, y) is on the board at all."""
        return 0 <= x < self.width and 0 <= y < self.height

    def is_empty(self, x: int, y: int) -> bool:
        """True if the square (x, y) is on the board and has no wall in it."""
        return self.is_inside(x, y) and (x, y) not in self.walls

    def cell_ahead(self, move: str = "straight") -> tuple[int, int]:
        """The (x, y) square you would land on if you made this move."""
        h = heading_after(self.you.heading, move)
        dx, dy = _DELTAS[h]
        return (self.you.x + dx, self.you.y + dy)

    def is_safe(self, move: str) -> bool:
        """True if this move lands on an empty square.

        Careful: "safe" means safe *this* tick. Another bot might be
        heading for the same square...
        """
        x, y = self.cell_ahead(move)
        return self.is_empty(x, y)

    @classmethod
    def _from_payload(cls, payload: dict) -> "State":
        you = Player(**payload["you"])
        others = [Player(**o) for o in payload["others"]]
        walls = {tuple(w) for w in payload["walls"]}
        return cls(payload["tick"], payload["width"], payload["height"],
                   you, others, walls)
