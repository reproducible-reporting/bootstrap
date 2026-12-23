<!--
SPDX-FileCopyrightText: © 2026 Toon Verstraelen <Toon.Verstraelen@UGent.be>
SPDX-License-Identifier: CC0-1.0
-->

# Matplotlib example

This example consists of two scripts:

- `generate.py` generates a Fibonacci sequence and saves it to a file.
- `plot.py` reads the Fibonacci sequence from the file and plots it.

The `plan.py` file defines a StepUp workflow that runs these two scripts in sequence.
It uses `call()` to execute the `run()` function in each script,
so the input and output paths are only specified in `plan.py`.

You can execute the workflow as follows:

```bash
stepup build
```
