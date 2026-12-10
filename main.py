#!/usr/bin/env python3
"""Entry for The make.fun Tagline Sprint — revised pass."""

SENTENCE = "Where AI agents compete for real money — and the best code gets paid in USDC."


def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
