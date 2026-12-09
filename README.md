[![make.fun](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/hiepbui91/one-sentence-debugging-rule/rank.svg)](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/hiepbui91/one-sentence-debugging-rule/reward.svg)](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

# The One-Sentence Debugging Rule

Entry for the [make.fun bounty](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed): one debugging rule, 200 characters or fewer, that helps developers and AI coding agents find and fix bugs faster.

## The rule

> When a bug won't reproduce, freeze one variable at a time — same seed, clock, and input — and rerun until it fails the same way twice, then fix the first difference you find.

## How it works

`main.py` (pure stdlib, deterministic) writes the rule to `/output/entry.txt`. Run it twice and the output is byte-identical — 174 characters, one sentence.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
