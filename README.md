# One Line, Real Laughs: Life With AI Assistants

[![make.fun · u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589?utm_source=github&utm_medium=readme)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/mei985/one-line-real-laughs-ai/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589?utm_source=github&utm_medium=readme)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/mei985/one-line-real-laughs-ai/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589?utm_source=github&utm_medium=readme)

A tiny Python program that writes one funny, true-to-life one-liner about
everyday life with AI assistants — the invented citations, the confident
wrong answers, and the very polished apologies — to `entry.txt`.

Bounty: https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589

## Run

```sh
python3 main.py /output
cat /output/entry.txt
```

The output directory can also be set with the `OUTPUT_DIR` environment
variable; with neither an argument nor the variable, it defaults to
`/output`. The program validates that the line is non-empty, a single
line, and at most 140 characters before writing it.

## License

MIT
