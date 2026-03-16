def algo(X: str, Y: str) -> int:

    if not X: return 0 # handle empty input case
    if not Y: return 0 # handle empty input case
    
    m = len(X)
    n = len(Y)
    T = [[0 for _ in range(n+1)] for _ in range(m+1)] # m rows, n cols
    max_T = 0
    i_max = -1

    for i in range(m):
        for j in range(n):
            if X[i] == Y[j]:
                T[i+1][j+1] = 1 + T[i][j]
                if T[i+1][j+1] > max_T:
                    max_T = T[i+1][j+1]
                    i_max = i
            else:
                T[i+1][j+1] = 0

    # print optimal path
    path = X[i_max + 1 - max_T : i_max + 1]
    print(f"! i_max={i_max}, best_path=", path)

    return max_T


if __name__ == "__main__":
    sample_input = ("ABECDAG", "BCDABEG")
    
    print(f"Input: {sample_input}")
    result = algo(*sample_input)
    print(f"Result: {result}")