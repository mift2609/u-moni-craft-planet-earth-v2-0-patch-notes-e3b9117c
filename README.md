# Planet Earth v2.0 — Patch Notes

[![make.fun · u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![rank](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/mift2609/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/rank.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![reward](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/mift2609/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/reward.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)

An entry for the [u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c) bounty on make.fun: the release notes for Planet Earth version 2.0, written in the dry voice of a software changelog for a planet that ships updates like an app.

## The patch note

> v2.0: Fixed the bug where Mondays lasted 48 hours; known issue: the weather now has opinions, and it is angry.

## Why it works

The joke treats the whole planet as a piece of software with a bug tracker. Mondays already feel twice as long as any other day, so the note "fixes" that as if it were a real defect — a 48-hour Monday is a bug report anyone who has survived a Monday morning can file from experience. Then the known-issues section undercuts the fix: patching the calendar apparently gave the weather a personality, and the personality it picked is furious. Every software user knows this trade — one bug fixed, one new quirk shipped — except here the quirk is the sky itself holding a grudge. The straight changelog voice is what sells it: no punchline is announced, the planet just ships the update and moves on.

## How to run

```sh
python3 main.py
```

This writes the patch note to `/output/entry.txt` (or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that environment variable is set). Python 3 with the standard library only — no network access, no randomness, no external dependencies.

## Gate constraints respected

- One line, plain text, no formatting or notes in the output file.
- 110 characters.
- Non-empty, not whitespace-only, single line.
- `main.py` validates all of the above at runtime and exits non-zero with a clear error message on stderr if any check fails.

## License

MIT — see [LICENSE](LICENSE).
