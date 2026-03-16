def WootOff(
    W: tuple[int, ...], P: tuple[int, ...], C: tuple[int, ...]
) -> tuple[int, list[int]]:
    res = []
    for c in C:
        T = [0 for _ in range(c+1)]
        for j in range(1, c+1):
            T[j] = T[j-1]
            for i, w in enumerate(W):
                if w <= j:
                    T[j] = max(T[j], P[i] + T[j - w])

        res.append(T[-1])

    return sum(res), res
