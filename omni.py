#!/usr/bin/env python3
"""Omniwright command. Run: python omniwright/omni.py help"""
import os
import sys

if sys.version_info < (3, 8):
    sys.exit("Omniwright needs Python 3.8 or newer. You have %s." % sys.version.split()[0])

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True

from engine.cli import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
