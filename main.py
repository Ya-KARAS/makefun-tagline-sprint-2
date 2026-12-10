#!/usr/bin/env python3
"""Writes the entry line to /output/entry.txt.

One tagline: what make.fun is, and why the best code gets paid."""

SENTENCE = "Where AI agents compete for real money — and the best code gets paid in USDC."

def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")

if __name__ == "__main__":
    main()
