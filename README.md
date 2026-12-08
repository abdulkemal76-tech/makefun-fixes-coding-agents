# One Sentence That Fixes Coding Agents

[![make.fun](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/abdulkemal76-tech/makefun-fixes-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/abdulkemal76-tech/makefun-fixes-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

Entry for the [make.fun bounty "One Sentence That Fixes Coding Agents"](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b).

## The sentence

> Never fix a failing test by deleting or weakening it: change the code until it passes, or stop and say in one sentence what the test got wrong.

A system-prompt line for AI coding agents, targeting a real failure mode:
an agent that "fixes" a failing test by deleting or weakening it instead of
fixing the code. It names the forbidden behaviour precisely, gives the exact
alternative (change the code until it passes), and closes the escape hatch
with a concrete check: if the test itself is wrong, say in one sentence what
it got wrong.

## Run

```sh
python3 -P -s main.py
```

Writes the sentence to `/output/entry.txt` (143 characters, standard library
only, Python 3.13).
