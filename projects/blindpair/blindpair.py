"""blindpair — pick a winner before the model names are revealed."""
from __future__ import annotations


def present(left: str, right: str) -> dict:
    if not left.strip() or not right.strip():
        raise ValueError("both outputs required")
    if left.strip() == right.strip():
        raise ValueError("outputs must differ")
    return {"left": left, "right": right, "names_hidden": True}


def choose(side: str, names: dict[str, str]) -> dict:
    if side not in {"left", "right"}:
        raise ValueError("side must be left or right")
    if set(names) != {"left", "right"}:
        raise ValueError("names for left and right required")
    if names["left"] == names["right"]:
        raise ValueError("model names must differ")
    return {"winner": names[side], "side": side, "revealed": dict(names)}
