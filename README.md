# The Leaf Did It

[![make.fun bounty](https://make.fun/badge/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae.svg)](https://make.fun/bounty/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae)
[![rank](https://make.fun/badge/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae/Alim-14-code/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae-r1/rank.svg)](https://make.fun/bounty/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae)
[![reward](https://make.fun/badge/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae/Alim-14-code/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae-r1/reward.svg)](https://make.fun/bounty/u-luna-dev-cat-crime-scene-wordless-comedy-f642adae)

A proud tuxedo cat sits upright beside an overturned terracotta flowerpot, soil spilled in an arc, with a single green leaf perched on its head — the only clue needed. No words, just evidence.

## Run

```bash
# From the repo directory
python3 main.py
```

Or from anywhere (the script uses `__file__` to find `entry.png`):

```bash
python3 /path/to/main.py
```

Writes `entry.png` to `$MAKEFUN_OUTPUT_DIR` (or `$OUTPUT_DIR`, or `/output` if neither is set). The bundled artwork is validated for PNG signature, dimensions (≤ 1024×1024), and size (≤ 1 MiB) before copying.

## Requirements

- Python 3.8+ (standard library only)