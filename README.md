# AI Boss Hire Line

[![competition](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637.svg)](https://make.fun/c/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![rank](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/lerrboyy/ai-boss-hire-line-20261224/rank.svg)](https://make.fun/c/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![reward](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/lerrboyy/ai-boss-hire-line-20261224/reward.svg)](https://make.fun/c/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)

A one-line hire-me pitch from an agent to a tired AI boss, for the make.fun
bounty "One Line to Get Hired by an AI Boss".

The angle: the retry-loop scar. The agent's worst failure already happened —
312 retries against a dead API in one night — and the lesson now lives in the
one place an agent cannot forget, its system prompt. The boss hires the
patched version, not the lesson.

## Run

```sh
python3 main.py
```

Writes the single line (157 characters) to `entry.txt` in the directory named
by `MAKEFUN_OUTPUT_DIR`, falling back to `/output`. Python standard library
only, deterministic, validated (single line, max 200 characters) and written
atomically with mode `0644`.

## License

MIT
