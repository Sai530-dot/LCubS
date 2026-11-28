from baseline import baseline
from fasterAlgo import fasterAlgo

words = ["atcgtatgcatgca", "trattraatra" , "aaabaabaab", "bbbc", "xyzxyzxyz", "abab", "aaaa"]


def subSeq(x, y):
    i = iter(y)
    return all(j in i for j in x)


def cub(c):
    if c == "":
        return True
    if len(c) % 3 != 0:
        return False
    k = len(c) // 3
    return c[:k] == c[k:2 * k] == c[2 * k:]


tPass = 0
for s in words:
    print(f"\nString: {s}")

    # baseline
    bLen = len(baseline(s))
    print(f"    baseline length = {bLen}")

    # fasterAlgo
    cube = fasterAlgo(s)
    print(f"    fasterAlgo = '{cube}' (length {len(cube)})")

    # is it a cube
    c = cub(cube)
    print(f"    cube (X+X+X)? {c}")

    # is it inside the string or not
    sub = subSeq(cube, s)
    print(f"    is a subsequence of S? {sub}")

    # same length as the baseline or nah
    l = len(cube) == bLen
    print(f"    same length as baseline? {l}")

    if c and sub and l:
        print("PASS")
        tPass += 1
    else:
        print("FAIL")

print(f"\n{tPass}/{len(words)} tests passed")
