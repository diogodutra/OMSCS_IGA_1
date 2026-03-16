def algo(X: tuple[float, ...]) -> float:

    if not X: return 0 # handle empty input case
    
    n = len(X)
    T = [[0 for _ in range(n)] for _ in range(n+1)] # V+1 rows, n+1 cols
    S = [[0] * i + [sum(X[i:j+1]) for j in range(i,n)] for i in range(n)]
    
    for d in range(n):
        for i in range(n-d):
            j = i + d
            T[i][j] = T[i+1][j]
            for k in range(i+1, j+1):
                newT = T[i][k-1] + T[k+1][j]
                T[i][j] = min(T[i][j], newT)
            T[i][j] += S[i][j]

    for row in T:
        print(row)

    return T[0][-1]


if __name__ == "__main__":
    sample_input = [.05, .4, .08, .04, .1, .1, .23],
    
    print(f"Input: {sample_input}")
    result = algo(*sample_input)
    print(f"Result: {result}")