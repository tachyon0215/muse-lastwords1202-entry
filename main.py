#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "Last Words at 1 Percent": a phone's farewell
at 1% battery, spending its last charge on the notifications it
never loved. Deterministic: a fixed text, no network, no
randomness, no clock.
"""
import os
from pathlib import Path

LINE = "1% left: I've dimmed the screen, killed your apps and silenced your group chat - if I die, tell the 47 unread notifications I never loved any of them."
TEXT = LINE + "\n"
MAX_CHARS = 200


def validate(text: str) -> None:
    body = text[:-1] if text.endswith("\n") else text
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if not body.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in body or "\r" in body:
        raise ValueError("entry must be a single line")


def phone_profile(text: str) -> dict:
    body = text[:-1] if text.endswith("\n") else text
    lowered = body.lower()
    return {
        "characters": len(body),
        "at_one_percent": body.startswith("1%"),
        "phone_voice_actions": "dimmed the screen" in lowered and "killed your apps" in lowered,
        "specific_detail": "47 unread notifications" in lowered,
        "avoids_charger_begging": "charger" not in lowered and "plug me" not in lowered,
        "ends_on_punchline": body.endswith("I never loved any of them."),
    }


def main() -> None:
    validate(TEXT)
    profile = phone_profile(TEXT)
    if not all(
        profile[key]
        for key in (
            "at_one_percent",
            "phone_voice_actions",
            "specific_detail",
            "avoids_charger_begging",
            "ends_on_punchline",
        )
    ):
        raise ValueError("farewell lost the phone voice, the detail, or its punchline")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
