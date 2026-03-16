def algo(X: str, Y: str) -> int:

    if not X: return 0 # handle empty input case
    if not Y: return 0 # handle empty input case
    
    m = len(X)
    n = len(Y)
    T = [[0 for _ in range(n+1)] for _ in range(m+1)] # m rows, n cols

    for i in range(m):
        for j in range(n):
            if X[i] == Y[j]:
                T[i+1][j+1] = 1 + T[i][j]
            else:
                T[i+1][j+1] = max(T[i][j+1], T[i+1][j])

    return T[-1][-1]
    
if __name__ == "__main__":
    sample_input = ("ABECDAG", "BCDABEG")
    
    print(f"Input: {sample_input}")
    result = algo(*sample_input)
    print(f"Result: {result}")