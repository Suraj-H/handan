#!/usr/bin/env python3
"""Binary Bayes updates for observed events. All rates after the first are conditional."""

import argparse
from fractions import Fraction as F
from typing import List, Tuple


def number(raw: str) -> F:
    value = raw.strip()
    if len(value) > 60 or any(c not in "0123456789./" for c in value):
        raise ValueError("Use a nonnegative decimal or fraction.")
    try:
        return F(value)
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError("Invalid number. Use a decimal or a fraction such as 1/6.") from exc


def rate(raw: str) -> F:
    text = raw.strip()
    value = number(text[:-1]) / 100 if text.endswith("%") else number(text)
    if not 0 <= value <= 1:
        raise ValueError("Use a rate from 0 to 1, a fraction, or a percent such as 5%.")
    return value


def fmt(x: F) -> str:
    return str(x) if x.denominator == 1 else format(float(x), ".7g")


def pct(p: F) -> str:
    shown = fmt(p * 100)
    if 0 < p < 1 and shown in ("0", "100"):
        return str(p) + " (exact fraction)"
    return shown + "%"


def update(p: F, a: F, b: F) -> Tuple[F, F]:
    hit, other = p * a, (1 - p) * b
    if hit + other == 0:
        raise ValueError("Observation impossible under this model. Recheck the prior and both rates.")
    return hit / (hit + other), hit + other


def compare(p: F, t: F) -> str:
    return "above" if p > t else "below" if p < t else "equal to"


def assess_check(p: F, fp: F, fn: F, check: List[str]) -> None:
    a, b, cost = rate(check[0]), rate(check[1]), number(check[2])
    current = min((1 - p) * fp, p * fn)
    after = F(0)
    for outcome, h, other in [("yes", a, b), ("no", 1 - a, 1 - b)]:
        # Use joint masses so an impossible branch contributes zero loss.
        x, y = p * h, (1 - p) * other
        if x + y == 0:
            print(f"Check {outcome} impossible under this model.")
            continue
        after += min(y * fp, x * fn)
        print(f"Check {outcome} | chance {pct(x + y)} | P(H) {pct(x / (x + y))} "
              f"| {compare(x / (x + y), fp / (fp + fn))} threshold")
    print(f"Expected loss now {fmt(current)} | after check including cost {fmt(after + cost)}")
    print(f"Break-even check cost {fmt(current - after)} | net benefit {fmt(current - after - cost)}")


def run(args: argparse.Namespace) -> None:
    if len(args.signal) > 1:
        raise ValueError("Use --signal once. Supply conditional rates with --then for later events.")
    if args.then and not args.signal:
        raise ValueError("Supply the first --signal before any --then steps.")
    if args.group is not None and args.group < 1:
        raise ValueError("Group size must be positive.")
    if args.check and not args.loss:
        raise ValueError("--check needs --loss with costs in the same units.")
    p = rate(args.prior)
    print(f"Prior {pct(p)}")
    if p in (0, 1):
        print("A prior of 0 or 1 is fixed by this model. Check the assumption.")
    seen = set()
    probability = F(1)
    steps = args.signal + args.then
    for name, given_h, given_other in steps:
        key = name.strip().casefold()
        if not key or key in seen:
            raise ValueError("Give each new observation a unique label. Count each event once.")
        seen.add(key)
        a, b = rate(given_h), rate(given_other)
        p, likelihood = update(p, a, b)
        probability *= likelihood
        ratio = fmt(a / b) if b else "infinite"
        print(f"{name} | given H {pct(a)} | given other {pct(b)} | LR {ratio} | P(H) {pct(p)}")
        if a == 0 or b == 0:
            print("A zero rate rules out a branch. Verify it is truly impossible.")
    if args.group is not None:
        matched = args.group * probability
        print(f"Expected among {args.group} | H and all signals {fmt(matched * p)} "
              f"| other and all signals {fmt(matched * (1 - p))} | total matching {fmt(matched)}")
    if args.threshold is not None or args.loss:
        if args.loss:
            fp, fn = map(number, args.loss)
            if not fp or not fn:
                raise ValueError("Both error costs must be positive.")
            t = fp / (fp + fn)
            print(f"Expected loss if acting {fmt((1 - p) * fp)} | if waiting {fmt(p * fn)}")
        else:
            t = rate(args.threshold)
            if t in (0, 1):
                raise ValueError("The threshold must be strictly between 0 and 1.")
        print(f"Posterior {compare(p, t)} threshold {pct(t)}")
        if 0 < p < 1:
            print(f"Next conditional LR for equality {fmt(t * (1 - p) / ((1 - t) * p))}")
        if args.check:
            assess_check(p, fp, fn, args.check)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--prior", required=True, help="P(H), for example 0.02, 2%% or 1/50")
    fields = ("NAME", "IF_H", "IF_OTHER")
    parser.add_argument("--signal", nargs=3, metavar=fields, action="append", default=[],
                        help="Rates of the first observed event")
    parser.add_argument("--then", nargs=3, metavar=fields, action="append", default=[],
                        help="Rates given all earlier events. Repeat for each new event.")
    parser.add_argument("--group", type=int, help="Initial group size for expected counts")
    rules = parser.add_mutually_exclusive_group()
    rules.add_argument("--threshold", help="User's action threshold")
    rules.add_argument("--loss", nargs=2, metavar=("FALSE_ALARM", "MISS"),
                       help="Costs of errors when both correct actions have zero cost")
    parser.add_argument("--check", nargs=3, metavar=("YES_IF_H", "YES_IF_OTHER", "COST"),
                        help="Assess a proposed binary check given all evidence, with --loss")
    args = parser.parse_args()
    try:
        run(args)
    except ValueError as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
