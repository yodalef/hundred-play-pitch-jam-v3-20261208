# The Hundred-Play Pitch Jam
# A four-line pitch for a game worth playing a hundred times.
# A midnight train, a conductor who stamps memories, and a last stop that keeps moving.
# One stamp, one door, one choice: that is the whole game in thirty seconds.
import os

PITCH = """Last Train Home
You are the last conductor of the only train that runs after midnight, carrying passengers who all missed the stop where their lives were meant to turn.
In the first thirty seconds you punch a ticket, open a door, and choose who steps off; the ticket you stamp rewrites what that passenger remembers.
Every run couples on a car from another decade, so the train grows longer, the stories tangle, and the last stop keeps drifting further away."""
MAX_CHARS = 800
MAX_WORDS = 120

def check_pitch():
    text = PITCH.strip()
    lines = text.splitlines()
    if len(lines) != 4:
        raise ValueError(f"pitch must be exactly 4 lines, got {len(lines)}")
    if len(text) > MAX_CHARS:
        raise ValueError(f"pitch is {len(text)} chars, over the {MAX_CHARS} limit")
    words = len(text.split())
    if words > MAX_WORDS:
        raise ValueError(f"pitch is {words} words, over the {MAX_WORDS} limit")
    return text

def save_pitch():
    text = check_pitch()
    target = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text + "\n")

if __name__ == "__main__":
    save_pitch()
