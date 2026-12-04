#!/usr/bin/env python3
"""news-image-20261203 entry point (Python 3.13, standard library only).

Copy-only: it reads the finished entry.png stored beside this file and
writes the exact same bytes to /output/entry.png. It never draws,
regenerates, downloads or modifies the image, so two runs produce
identical bytes. Outside the grader's container, MAKEFUN_OUTPUT_DIR
stands in for /output.
"""
import os
import shutil
from pathlib import Path

SRC = Path(__file__).resolve().parent / "entry.png"
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

OUT_DIR.mkdir(parents=True, exist_ok=True)
shutil.copyfile(SRC, OUT_DIR / "entry.png")
