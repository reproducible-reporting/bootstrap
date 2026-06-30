#!/usr/bin/env python3
# SPDX-FileCopyrightText: © 2026 Toon Verstraelen <Toon.Verstraelen@UGent.be>
# SPDX-License-Identifier: CC0-1.0

from stepup.core.api import run, static

static("generate.py", "plot.py")
run("./generate.py", out="output/fib.txt")
run("./plot.py", inp=["output/fib.txt"], out=["output/plot.png"])
