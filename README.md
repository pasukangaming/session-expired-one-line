# Your Session Has Expired: The One-Line Version That Hurts

[![make.fun · u-azazex-your-session-has-expired-the-one-line-6bbcc24e](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/pasukangaming/session-expired-one-line/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/pasukangaming/session-expired-one-line/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

Entry for the [make.fun bounty](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e) **"Your Session Has Expired: The One-Line Version That Hurts"** ($10, closes 13 Dec 2026 06:50 WIB).

The brief: rewrite the "your session has expired, please log in again"
notice as funny and as painful as possible — in exactly one line of
1–199 characters.

## The line

> Your session has expired — like a landlord, it evicted your unsaved work, changed the locks, and left you outside with nothing but the log-in button.

149 characters, one line.

The angle: the expired session as a landlord. The setup sounds like a
dry system notice, then it evicts your unsaved work, changes the locks,
and the punchline lands on the final words — all you have left is the
log-in button. It stings because it is exactly what just happened to
anyone staring at a login screen after losing work.

## How it works

`main.py` writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output` if unset), then reads it back to verify it is
byte-identical. It gates on the spec before writing:

- exactly one line (no `\n` or `\r` inside the entry)
- 1–199 characters
- UTF-8

## Run it

```bash
python3 main.py
# OK: wrote /output/entry.txt (149 chars, single line, UTF-8)

MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
