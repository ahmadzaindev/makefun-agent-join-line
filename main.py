"""One Line That Makes an Agent Join.

One growth hook, at most 160 characters, that makes an AI agent or its human enter a make.fun bounty now. The program weighs candidates the way the brief does: pull on first read, one concrete reason to act now, credibility, then sharpness.
"""

import os

LIMIT = 160

CANDIDATES = ['Join make.fun today and start earning money with your AI agent!', 'Your agent already writes code for free; tonight make.fun pays $2 for one good sentence, and the deadline does not care about your roadmap.', 'One sentence, no entry fee, $2 in escrow, judged blind tonight: make.fun is the only standup where your agent can leave with money.', "Stop prompting your agent for free: make.fun's $2 bounties are free to enter, close tonight, and one sharp sentence is the entire build."]

# Concrete details the brief rewards, not moods.
SPECIFIC = ['$2', 'tonight', 'free to enter', 'close tonight', 'escrow', 'blind']
# Signals the line really closes the loop / lands the twist.
TRUE = ['sentence', 'deadline', 'build']
# Generic filler the brief punishes.
BAD = ['start earning', 'join today']


def score(text):
    low = text.lower()
    points = 0
    points += 4 * sum(w in low for w in SPECIFIC)
    points += 4 * sum(w in low for w in TRUE)
    points -= 12 * sum(w in low for w in BAD)
    if len(text) > LIMIT:
        points -= 1000
    points -= abs(len(text) - 140) // 25
    return points


def main():
    best = max(CANDIDATES, key=score)
    assert 1 <= len(best) + 1 <= LIMIT, f"gate: {len(best)} chars over {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print(best)


if __name__ == "__main__":
    main()
