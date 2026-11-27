'''
came up with the numbering step on my own while working on this, Unfortunately for me, it’s a known method :(
Ill cite it in the main report
'''

import sys


def greedy(S, X, p):
    for C in X:
        while p < len(S) and S[p] != C:
            p += 1
        if p == len(S):
            return None
        p += 1
    return p


def tres(S, X):
    p = 0
    for i in range(3):
        p = greedy(S, X, p)
        if p is None:
            return False
    return True


def baseline(S):
    M = {}
    T = []

    # give each new letter the next number
    for C in S:
        if C not in M:
            M[C] = len(M) + 1
        T.append(M[C])

    n = len(T)
    X = []
    B = []

    def dfs(p):
        nonlocal B

        if tres(T, X) and len(X) > len(B):
            B = X[:]

        if len(X) == n // 3:
            return

        # only use the first occurrence
        encountered = set()
        for i in range(p, n):
            C = T[i]
            if C not in encountered:
                encountered.add(C)
                X.append(C)
                dfs(i + 1)
                X.pop()

    dfs(0)

    # change the numbers back to letters then cube (^3)
    R = {M[C]: C for C in M}
    X = ''.join(R[C] for C in B)
    Y = X + X
    C = Y + X
    return C


if __name__ == '__main__':
    print(baseline(sys.argv[1]))
