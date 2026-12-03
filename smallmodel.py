"""A blind pick is kept only when the revealed winner is the small model."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['blindpair']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import blindpair

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, side):
    shown = blindpair.present("renews in March", "renews in June")
    if not shown["names_hidden"]:
        return _refuse("names leaked early")
    row = blindpair.choose(side, {"left": "small", "right": "large"})
    if row["winner"] != "small":
        return _refuse(row["winner"])
    return _keep(directory, row["winner"])
