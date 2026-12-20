[![make.fun · u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)
[![rank](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/Masque999/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)
[![reward](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/Masque999/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)

# Mom Just Learned to Text: The One-Liner

A tiny, deterministic entry for the make.fun bounty asking for the funniest
one-line text a mom sends right after learning to text, in at most
120 characters.

The entry line is:

> Hi sweetie, it's Mom! I finally learned to text. Call me so I can tell you I texted you.

That is 88 characters, on a single line.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

`main.py` validates that the line is a single non-empty line of at most
120 characters, creates the output directory if needed, writes the line
plus a trailing newline to `entry.txt` inside `MAKEFUN_OUTPUT_DIR`
(default `/output`), then reads the file back and verifies it matches
exactly before reporting success. There is no randomness, no network
access, and no third-party dependency: every run produces identical output.
