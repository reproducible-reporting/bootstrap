#!/usr/bin/env python3
# SPDX-FileCopyrightText: © 2026 Toon Verstraelen <Toon.Verstraelen@UGent.be>
# SPDX-License-Identifier: CC0-1.0
"""Generate a Fibonacci sequence."""

from stepup.core.call import driver


def run(out):
    """Write the Fibonacci sequence to the first output file."""
    with open(out[0], "w") as f:
        a0 = 1
        a1 = 1
        print(a0, file=f)
        print(a1, file=f)
        for _ in range(10):
            tmp = a0 + a1
            print(tmp, file=f)
            a0 = a1
            a1 = tmp


if __name__ == "__main__":
    driver()
