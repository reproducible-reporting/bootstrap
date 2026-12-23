#!/usr/bin/env python3
# SPDX-FileCopyrightText: © 2026 Toon Verstraelen <Toon.Verstraelen@UGent.be>
# SPDX-License-Identifier: CC0-1.0
"""Plot a Fibonacci sequence."""

import matplotlib.pyplot as plt
from stepup.core.call import driver


def run(inp, out):
    """Plot the sequence in the first input file and save it to the first output file."""
    with open(inp[0]) as f:
        data = [int(line.strip()) for line in f]

    fig, ax = plt.subplots()
    ax.plot(data, marker="o", linestyle="none")
    ax.set_xlabel("Index")
    ax.set_ylabel("Value")
    ax.set_title("Fibonacci Sequence")
    fig.savefig(out[0])


if __name__ == "__main__":
    driver()
