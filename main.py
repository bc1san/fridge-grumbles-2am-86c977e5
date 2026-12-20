#!/usr/bin/env python3
"""One-liner comic entry — Fridge grumbles at 2 AM.
Write 1 line (≤139 chars) to /output/entry.txt.
Judged head-to-head by AI comedy judge.
"""
import os, sys
s = "Fridge at 2 AM: 🦗 A cricket's solo tour of the crisper drawer, where the celery's last crunch echoes like a standing ovation."
assert "\n" not in s and "\r" not in s
assert len(s) <= 2000
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(s)
print(f"✍️  {len(s)} chars, single-line OK")