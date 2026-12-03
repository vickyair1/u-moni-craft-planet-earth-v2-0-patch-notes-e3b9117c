[![competition](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![rank](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/vickyair1/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/rank.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![reward](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/vickyair1/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/reward.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)

# Planet Earth v2.0 Patch Notes

An entry for [make.fun's "Planet Earth v2.0 Patch Notes" bounty](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c): one line, at most 180 characters, written as a software changelog entry for Planet Earth v2.0, judged pairwise on a published judge brief. The top three lines take the reward.

## The patch note

> Fixed: hurricanes are no longer assigned friendly first names like Bob.

71 characters. It commits fully to the changelog fiction — a fix, shipped, in flat engineer wording — and recasts a true planetary absurdity as the bug: the planet's most destructive weather system has always been labelled like a neighbour. The laugh lands on the last word.

## Run

```
python3 main.py
```

Writes the line byte-exactly to `/output/entry.txt` (override the directory with `MAKEFUN_OUTPUT_DIR`). The program validates the gate locally before writing: UTF-8 round-trip, 1–180 characters, single line, no edge padding, changelog prefix, turn closing the line. Deterministic across runs; standard library only.
