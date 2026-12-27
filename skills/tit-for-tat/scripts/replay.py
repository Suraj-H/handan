"""Compare two responses to the same game. Only the stated errors change intended moves."""

from __future__ import annotations

import argparse
from typing import Iterator, Literal

Move = Literal["C", "D"]
FLIP: dict[Move, Move] = {"C": "D", "D": "C"}


def play(
    rounds: int, opponent: str, flip_a: set[int], flip_b: set[int], forgive_once: bool
) -> Iterator[tuple[Move, Move]]:
    """Use last round's actual moves for both choices, then apply execution errors."""
    last_a: Move = "C"
    last_b: Move = "C"
    for turn in range(1, rounds + 1):
        a = last_b
        if a == "D" and forgive_once:
            a = "C"
            forgive_once = False
        b = last_a
        if opponent == "defect":
            b = "D"
        elif opponent == "cooperate":
            b = "C"
        last_a = FLIP[a] if turn in flip_a else a
        last_b = FLIP[b] if turn in flip_b else b
        yield last_a, last_b


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rounds", type=int, default=10)
    parser.add_argument("--opponent", choices=["tft", "defect", "cooperate"], default="tft")
    for player in ("a", "b"):
        parser.add_argument(
            f"--flip-{player}", action="append", type=int, default=[], metavar="ROUND",
            help="Reverse this player's intended move. Repeat this flag for another round."
        )
    parser.add_argument("--payoffs", type=int, nargs=4, default=[3, 0, 5, 1],
                        metavar=("CC", "CD", "DC", "DD"), help="Points for the first player")
    parser.add_argument("--trace", action="store_true", help="Show each pair of actual moves")
    args = parser.parse_args()
    if args.rounds < 1:
        parser.error("Choose at least one round.")
    for turns in (args.flip_a, args.flip_b):
        if len(set(turns)) != len(turns) or any(t < 1 or t > args.rounds for t in turns):
            parser.error("Each player's error rounds must be distinct and within the game.")
    reward, loss, gain, penalty = args.payoffs
    if not gain > reward > penalty > loss:
        parser.error("Prisoner's Dilemma payoffs require DC > CC > DD > CD.")
    points = dict(zip(("CC", "CD", "DC", "DD"), args.payoffs))
    print(f"Rounds={args.rounds} B={args.opponent} flips(A)={args.flip_a} flips(B)={args.flip_b}")
    print(f"Points per player, own move first {points}")
    for once, label in ((False, "strict"), (True, "forgive-once")):
        total_a = total_b = mutual = 0
        moves = play(args.rounds, args.opponent, set(args.flip_a), set(args.flip_b), once)
        for turn, (a, b) in enumerate(moves, 1):
            total_a += points[a + b]
            total_b += points[b + a]
            mutual += a == b == "C"
            if args.trace:
                print(f"{label} {turn}  {a}{b}  A={total_a} B={total_b}")
        print(f"{label}  A={total_a} B={total_b} joint={total_a + total_b} CC={mutual}")


if __name__ == "__main__":
    main()
