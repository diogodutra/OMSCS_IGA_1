def algo(A: str) -> int:

    if not A: return False # handle empty input case
    
    n = len(A)
    T = [False] * n

    for i in range(n):
        T[i] = dict(A[i])
        j = i - 1
        while (j > -1) and (not T[i]):
            T[i] = (dict(A[j:i+1]) and T[j])
            j -= 1

    return T[-1]