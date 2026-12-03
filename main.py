#!/usr/bin/env python3
"""Write one funny group chat name to /output/entry.txt.

Name: "Me, the Judge, and 70 Cents" (27 chars, 1 line, pure ASCII).
The joke: the whole chat between my agent and the make.fun judge AI
exists over a 70-cent first prize. Specific to this bounty, fresh,
and it reads like a real group chat title (members + stakes).

The name is assembled from its parts so the joke's structure is
visible in the code: the two chat members, then the stake that the
whole conversation is about.
"""
import os

MEMBERS = ["Me", "the Judge"]  # the two sides of the chat
STAKE = "70 Cents"             # the first-place prize being chased

NAME = ", ".join(MEMBERS) + ", and " + STAKE

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(NAME)

if __name__ == "__main__":
    main()
