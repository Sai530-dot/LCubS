import csv
import random
import statistics
import time
import tracemalloc

from baseline import baseline
from fasterAlgo import fasterAlgo


lengths = [8, 12, 16, 20, 24, 28, 32, 36, 40, 48, 60, 80]
alphaSizes = [2, 4, 26]
runs = 3
tim = 2.0
mem = 64
letters = "abcdefghijklmnopqrstuvwxyz"

algo = [("baseline", baseline), ("fasterAlgo", fasterAlgo)]

res = []
stopped = set()


# measure time, memory and length
def run_one(algorithm, s):
    tracemalloc.start()

    start = time.perf_counter()
    r = algorithm(s)
    secs = time.perf_counter() - start

    cur, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    mem = peak / (1024 * 1024)

    return secs, mem, len(r)


for k in alphaSizes:
    for n in lengths:
        print(f"\nalphabet size {k}, string length {n}")

        # Step 2: generate the same random strings each time
        random.seed(1000 * k + n)

        strings = [
            "".join(random.choice(letters[:k]) for i in range(n))
            for j in range(runs)
        ]

        answers = {}

        # run both algorithms
        for name, alg in algo:

            if (name, k) in stopped:
                print(f"  {name}: skipped")
                res.append([name, k, n, "", "", "skipped"])
                continue

            times = []
            memories = []
            answers[name] = []
            note = ""

            for s in strings:
                seconds, memory, found = run_one(alg, s)

                times.append(seconds)
                memories.append(memory)
                answers[name].append(found)

                if seconds > tim or memory > mem:
                    stopped.add((name, k))
                    note = "over limit"
                    break

            median = statistics.median(times)
            peak = max(memories)

            print(f"  {name}:")
            print(f"    time: {median:.6f} s")
            print(f"    memory: {peak:.6f} MiB")

            if note:
                print(f"    {note}")

            res.append([
                name, k, n, median, peak, note
            ])

        # check that the answers match
        if "baseline" in answers and "fasterAlgo" in answers:
            count = min(len(answers["baseline"]), len(answers["fasterAlgo"]))
            match = (answers["baseline"][:count] == answers["fasterAlgo"][:count])

            print(f"  same length? {match}")
            print(f"  compared {count}/{runs} strings")


# save the output
with open("results.csv", "w", newline="") as f:
    writer = csv.writer(f)

    writer.writerow([
        "alg",
        "alphabet",
        "n",
        "median_seconds",
        "peak_mib",
        "note"
    ])

    writer.writerows(res)

print("\nsaved res.csv")