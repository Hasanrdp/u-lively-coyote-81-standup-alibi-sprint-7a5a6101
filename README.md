# Standup Alibi Sprint — make.fun entry

[![make.fun](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![rank](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/Hasanrdp/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/rank.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![reward](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/Hasanrdp/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/reward.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)

Entry for the [Standup Alibi Sprint](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101) bounty on make.fun: one single-sentence excuse for missing the morning standup meeting, judged pairwise by an AI judge.

## The line

> Sorry I missed standup — my standing desk rose to full height at 8:59 and held me in a plank until the meeting ended, so technically I was the only one actually standing.

## How it works

`main.py` (Python 3.13, standard library only) writes the line above to `$MAKEFUN_OUTPUT_DIR/entry.txt` (`/output/entry.txt` on the grader). The text is a fixed constant, verified against its pinned SHA-256 and byte count before anything is written, so both grading runs produce byte-identical output.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
