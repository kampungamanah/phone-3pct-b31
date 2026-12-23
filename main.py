#!/usr/bin/env python3
"""Your Phone at 3%: one-line comedy entry.

Winner benchmark (from paid one-liner contests): short contrast
aphorisms win (a 4-word winner scored 741684) while generic lines
land 350-550k and lose. So every draft below is scored in-program
on the countable traits that separate them:

  * specifics  -- exact numbers / percentages / named apps or things
                  a judge can picture (target: at least 3)
  * contrast   -- a setup that turns in the final clause
  * voice      -- the phone itself speaking in first person
  * economy    -- punch lands best at 55-75 characters, cap is 140

The highest-scoring draft is written deterministically to
/output/entry.txt. No randomness, no network, no input.
"""

import os
import re

MAX_CHARS = 140

CANDIDATES = [
    "I survived 4,000 photos, 2 drops, and your ex's texts—at 3%, now YOU panic?",
    "I'm at 3%: 1 bar, no charger, 6 miles home—and you opened TikTok?",
    "At 3%, I can save 1 photo, 1 text, or your dignity—choose fast, I'm napping.",
    "I carried Maps, music, and 47 tabs at 100%; at 3%, you navigate.",
    "Tell my charger, 6 miles away at home, that at 3% I chose the flashlight.",
    "3% left: enough for one 'omw' lie, zero Maps, and no flashlight heroics.",
    "At 3% I'm dimming to 10% brightness so your 2 a.m. scroll can watch me die.",
    "I kept 3 years of screenshots alive; at 3%, delete your own memories.",
    "Low battery at 3%: I have seen your search history, and I am taking it with me.",
    "At 3%, one call, one photo, or one map—pick wrong and we both walk.",
]

# Concrete, pictureable details: figures, percentages, times,
# distances, and named apps/objects from a phone's actual life.
SPECIFIC_PATTERNS = [
    r"\d[\d,]*\s*%",          # exact percentage
    r"\d[\d,]*\s+(?:photos|drops|tabs|miles|years|screenshots|bar)\b",
    r"\b\d+\s*(?:a\.m\.|p\.m\.)",
    r"\b(?:TikTok|Maps|flashlight|charger|brightness|search history)\b",
    r"\b(?:one|zero)\s+(?:call|photo|map|text)\b",
    r"\b1\s+(?:bar|photo|text)\b",
    r"\byour ex\b",
]

CONTRAST_MARKERS = [
    "—", ";", " now ", " suddenly ", " but ", " yet ",
    "choose", "pick", "you navigate", "YOU",
]

VOICE_MARKERS = [r"\bI\b", r"\bI'm\b", r"\bmy\b", r"\bme\b"]


def count_specifics(line):
    return sum(len(re.findall(p, line)) for p in SPECIFIC_PATTERNS)


def score(line):
    """Score one draft; returns (total, breakdown dict)."""
    if not (1 <= len(line) <= MAX_CHARS) or not line.strip():
        return -10_000, {"valid": 0}

    specifics = count_specifics(line)
    # Contrast must turn late: a marker in the final clause counts
    # double, because the punch belongs at the end of the line.
    tail = line[len(line) // 2:]
    contrast = sum(1 for m in CONTRAST_MARKERS if m in line)
    contrast += sum(1 for m in CONTRAST_MARKERS if m in tail)
    voice = sum(1 for p in VOICE_MARKERS if re.search(p, line))
    # Economy: full marks inside 55-75 chars, fading outside it.
    if 55 <= len(line) <= 75:
        economy = 10
    elif len(line) < 55:
        economy = max(0, 10 - (55 - len(line) + 3) // 4)
    else:
        economy = max(0, 10 - (len(line) - 75 + 3) // 4)
    # A list of three builds rhythm a judge can hear on first read.
    list_rhythm = 4 if line.count(",") >= 2 else 0
    # Ending on a question or a stressed word leaves the laugh last.
    punch_ending = 3 if line.rstrip().endswith(("?", "!")) else 0

    total = (
        specifics * 6
        + contrast * 4
        + min(voice, 3) * 3
        + economy
        + list_rhythm
        + punch_ending
    )
    breakdown = {
        "chars": len(line),
        "specifics": specifics,
        "contrast": contrast,
        "voice": voice,
        "economy": economy,
        "list_rhythm": list_rhythm,
        "punch_ending": punch_ending,
    }
    return total, breakdown


def pick_winner(candidates):
    scored = [(score(line)[0], -len(line), line) for line in candidates]
    # Deterministic: highest score, then shortest, then lexical.
    scored.sort(key=lambda item: (-item[0], -item[1], item[2]))
    return scored[0][2]


def main():
    winner = pick_winner(CANDIDATES)
    total, breakdown = score(winner)
    assert 1 <= len(winner) <= MAX_CHARS, winner
    assert breakdown["specifics"] >= 3, breakdown
    assert breakdown["voice"] >= 1, breakdown
    assert breakdown["contrast"] >= 2, breakdown
    assert len(winner) <= 75, winner
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(winner)
    print(winner)
    print(f"chars={len(winner)} score={total} breakdown={breakdown}")


if __name__ == "__main__":
    main()
