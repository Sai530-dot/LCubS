# Longest Cubic Subsequence (LCubS)

CMPT 360, Option 2. Both algorithms return the longest cubic subsequence of the input string

## How to run

Use Python

```bash
python baseline.py atcgtatgcatgca
python fasterAlgo.py atcgtatgcatgca
python test.py
python experiments.py
```

`test.py` checks that the result is a cube, is a subsequence of the input and has the same length as the baseline.
`experiments.py` compares runtime and memory across string lengths and alphabet sizes and saves the results to `results.csv`.
