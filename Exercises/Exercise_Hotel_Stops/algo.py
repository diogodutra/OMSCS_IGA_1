def cost(a1: float, a2:float) -> float:
    cost = (200 - abs(a1 - a2))
    return cost * cost


def algo(A: tuple[int, ...]) -> int:

    if not A: return 0 # handle empty input case

    n = len(A)
    T = [None] * n
    i_prev = [0] * n

    for i in range(n):
        T[i] = cost(0, A[i])
        for j in range(i):
            if (T[j] >= T[i]): continue
            penalty = cost(A[i], A[j]) + T[j]
            if (penalty >= T[i]): continue
            T[i] = penalty
            i_prev[i] = j

    i_path = i_prev[-1]
    path = [A[-1]]
    while i_path > 0:
        path.append(A[i_path])
        i_path = i_prev[i_path]

    path.reverse()
    print(f"best path:{path}")

    return T[-1]


if __name__ == "__main__":# Example: Hotels at 150, 380, and 450 miles
    # sample_input = (150, 380, 450)\
    sample_input = (200, 400, 600)
    result = algo(sample_input)
    
    print(f"Input Hotels: {sample_input}")
    print(f"Minimum Penalty: {result}")