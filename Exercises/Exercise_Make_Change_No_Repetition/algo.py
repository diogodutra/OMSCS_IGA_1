def algo(X: tuple[int, ...], V: int) -> bool:

    if V == 0: return True # simple case zero value
    if not X: return False # handle empty input case
    
    n = len(X)
    T = [[0 for _ in range(V+1)] for _ in range(n+1)] # V+1 rows, n+1 cols

    for i in range(1,n+1):
        for j in range(1,V+1):
            if X[i-1] > j:
                T[i][j] = T[i-1][j]
            else:
                T[i][j] = max(T[i-1][j], X[i-1] + T[i-1][j-X[i-1]])

    return any(t == V for t in T[-1])


if __name__ == "__main__":
    # sample_input = ([1, 5, 10, 20], 16)
    # sample_input = ([3, 7, 11], 20)
    # sample_input = ([5, 5, 10], 20)
    sample_input = ([], 0)
    
    print(f"Input: {sample_input}")
    result = algo(*sample_input)
    print(f"Result: {result}")