#!/usr/bin/env python3
"""Strong password generator.

Coded by Sultan Alhajlah — @AICBOXS | www.AICBOX.com

Uses the `secrets` module (cryptographically secure randomness) and guarantees
that every selected character class appears at least once.
"""
import argparse
import math
import secrets
import string
import sys

LOWER = string.ascii_lowercase
UPPER = string.ascii_uppercase
DIGITS = string.digits
SYMBOLS = "!#$%&()*+,-./:;<=>?@[]^_{|}~"
AMBIGUOUS = set("Il1O0o|")


def build_classes(lower=True, upper=True, digits=True, symbols=True, no_ambiguous=False):
    classes = [c for c, on in ((LOWER, lower), (UPPER, upper), (DIGITS, digits), (SYMBOLS, symbols)) if on]
    if no_ambiguous:
        classes = ["".join(ch for ch in c if ch not in AMBIGUOUS) for c in classes]
    classes = [c for c in classes if c]
    if not classes:
        raise ValueError("at least one character class must be enabled")
    return classes


def generate(length=16, **opts):
    """Return a password of `length` characters drawn with `secrets`."""
    classes = build_classes(**opts)
    if length < len(classes):
        raise ValueError(f"length must be at least {len(classes)} to include every selected class")
    alphabet = "".join(classes)
    chars = [secrets.choice(c) for c in classes]                      # one from each class
    chars += [secrets.choice(alphabet) for _ in range(length - len(chars))]
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)


def entropy_bits(length, **opts):
    """Approximate entropy of a password from the selected alphabet."""
    return length * math.log2(len("".join(build_classes(**opts))))


def main(argv=None):
    p = argparse.ArgumentParser(description="Generate strong random passwords (cryptographically secure).")
    p.add_argument("-l", "--length", type=int, default=16, help="password length (default: 16)")
    p.add_argument("-n", "--count", type=int, default=1, help="number of passwords (default: 1)")
    p.add_argument("--no-lower", action="store_true", help="exclude lowercase letters")
    p.add_argument("--no-upper", action="store_true", help="exclude uppercase letters")
    p.add_argument("--no-digits", action="store_true", help="exclude digits")
    p.add_argument("--no-symbols", action="store_true", help="exclude symbols")
    p.add_argument("--no-ambiguous", action="store_true", help="exclude look-alike characters (Il1O0o|)")
    p.add_argument("--entropy", action="store_true", help="print the estimated entropy to stderr")
    a = p.parse_args(argv)
    opts = dict(lower=not a.no_lower, upper=not a.no_upper, digits=not a.no_digits,
                symbols=not a.no_symbols, no_ambiguous=a.no_ambiguous)
    if a.count < 1:
        p.error("--count must be at least 1")
    try:
        for _ in range(a.count):
            print(generate(a.length, **opts))
    except ValueError as e:
        p.error(str(e))
    if a.entropy:
        print(f"~{entropy_bits(a.length, **opts):.0f} bits of entropy", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
