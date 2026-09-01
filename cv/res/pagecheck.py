#!/usr/bin/env python3
"""Fail the build unless the resume PDF is exactly one page.

The page is full to within a few millimetres, so a single added bullet can
push it over without anyone noticing until it is already sent somewhere.
"""
import re
import sys

PAGES_WANTED = 1

data = open(sys.argv[1], "rb").read()
n = len(re.findall(rb"/Type\s*/Page[^s]", data))
print(f"PDF is {n} page(s)")
if n != PAGES_WANTED:
    sys.exit(f"FAIL: resume must be {PAGES_WANTED} page; "
             f"adjust the density knobs in res/resume.css or cut content")
