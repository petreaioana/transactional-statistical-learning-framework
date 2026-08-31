#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Run the complete public-data reproduction workflow."""
from __future__ import annotations

import subprocess
import sys

SCRIPTS = [
    "src/analysis/01_reproduce_public_core.py",
    "src/analysis/03_reproduce_temporal_inference.py",
    "src/analysis/02_run_robustness_validation.py",
]

for script in SCRIPTS:
    print(f"\n=== Running {script} ===")
    subprocess.run([sys.executable, script], check=True)

print("\nPublic-data reproduction workflow completed successfully.")
