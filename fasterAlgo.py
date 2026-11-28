'''

Took the take/discard concept from LIS and used it for the 3string LCS
Instead of the suffixes though, this goes over prefixes

prefix sums so counting a letter in any part is just subtracting one
skip cuts where u <= len(X), stop when len(X) == U
sorted the cuts by bound so the best ones get tried first
greedy start, removed letters that show up less than 3 times
and counted each letter's min across the 3 parts and added them up

'''


import sys
from collections import Counter


def lcs(A, B, C):
    a, b, c = len(A), len(B), len(C)
    D = [[[0] * (c + 1) for j in range(b + 1)]
         for i in range(a + 1)]

    # D[i][j][k] is the lcs
    for i in range(1, a + 1):
        for j in range(1, b + 1):
            for k in range(1, c + 1):
                if A[i - 1] == B[j - 1] == C[k - 1]:
                    D[i][j][k] = D[i - 1][j - 1][k - 1] + 1
                else:
                    D[i][j][k] = max(D[i - 1][j][k], D[i][j - 1][k], D[i][j][k - 1])

    X = []
    i, j, k = a, b, c
    while i and j and k:
        if A[i - 1] == B[j - 1] == C[k - 1]:
            X.append(A[i - 1])
            i -= 1
            j -= 1
            k -= 1
        elif D[i][j][k] == D[i - 1][j][k]:
            i -= 1
        elif D[i][j][k] == D[i][j - 1][k]:
            j -= 1
        else:
            k -= 1
    X.reverse()
    return ''.join(X)


def fasterAlgo(S):
    F = Counter(S)

    # a letter must appear at least three times to be part of a cube
    S = ''.join(C for C in S if F[C] >= 3)
    F = Counter(S)
    n = len(S)
    if n == 0:
        return ''

    # start with a cube made of just one letter
    C = max(F, key=lambda k: F[k])
    X = C * (F[C] // 3)
    U = sum(v // 3 for v in F.values())
    if len(X) == U:
        return X * 3

    # P[C][i] counts C in S before index i
    P = {}
    for C in F:
        P[C] = [0]
        for L in S:
            lst = P[C]
            last = lst[-1]
            if L == C:
                last += 1
            lst.append(last)

    # try every way to cut S into three parts
    cuts = []
    for i in range(1, n - 1):
        for j in range(i + 1, n):
            if min(i, j - i, n - j) <= len(X):
                continue
            u = 0
            for C in F:
                p = P[C]
                u += min(p[i], p[j] - p[i], p[n] - p[j])
            if u > len(X):
                cuts.append((u, i, j))

    # try the cuts with the biggest possible answer first
    cuts.sort()
    cuts.reverse()
    for u, i, j in cuts:
        if u <= len(X):
            break
        Y = lcs(S[:i], S[i:j], S[j:])
        if len(Y) > len(X):
            X = Y
        if len(X) == U:
            break

    return X * 3


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit()
    print(fasterAlgo(sys.argv[1]))