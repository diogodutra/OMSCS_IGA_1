def algo(k: int, M: tuple[int, ...], P: tuple[int, ...]) -> int:

    if not M: return 0 # handle empty input case
    if not P: return 0 # handle empty input case
    
    n = len(M)
    if n != len(P): return 0 # handle ill input case

    T = [0] * (n+1)
    i_prev = [-1] * n

    T[1] = P[0]
    for i in range(1,n):
        j = i - 1
        while ((j > -1) and (M[i] - M[j] < k)):
            j -= 1

        T[i+1] = P[i] + T[j+1]
        i_prev[i] = j

    max_profit = max(T)

    i_path = T.index(max_profit) - 1 #i_prev[-1]
    path = []
    while i_path > -1:
        path.append(M[i_path])
        i_path = i_prev[i_path]

    path.reverse()
    print(f"best path:{path}")

    return max(T)


if __name__ == "__main__":
    # sample_input = (20, (10, 140, 150, 165), (10, 5, 20, 50))
    sample_input = (100, (10, 20, 30), (50, 60, 70))
    result = algo(*sample_input)
    
    print(f"Input: {sample_input}")
    print(f"Result: {result}")