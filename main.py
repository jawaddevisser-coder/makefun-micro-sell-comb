"""Sell-a-comb-to-a-bald-man entry for make.fun.

Writes the sales line to /output/entry.txt for the judge.
"""
import os

# 119 characters: names the comb, gives the $2 price and the shine reason.
LINE = "This comb is just $2 \u2014 not for hair, for the shine: one stroke a day and your head will out-gloss every mirror in town."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
