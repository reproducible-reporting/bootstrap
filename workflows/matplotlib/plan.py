#!/usr/bin/env python3
# SPDX-FileCopyrightText: © 2026 Toon Verstraelen <Toon.Verstraelen@UGent.be>
# SPDX-License-Identifier: CC0-1.0

from stepup.core.api import call, static

static("generate.py", "plot.py")
call("./generate.py", "run", out="output/fib.txt")
call("./plot.py", "run", inp="output/fib.txt", out="output/plot.png")
