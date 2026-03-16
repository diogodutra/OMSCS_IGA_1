def algo_iter(X: tuple[int, ...], # input array
              v: int, # value which we want the index
              j_min: int, # min index which v is never contained
              j: int, # lower search bound
              i: int, # upper search bound
              ) -> int:
    # if v == X[j-1]: return j-1
    
    if v > X[i-1]:
        i_new = min(2*i, len(X))
        if v == X[i_new-1]: return i_new-1
        return algo_iter(X, v, i, i, i_new)
    else:
        if v > X[j-1]:
            j_new = (j+i)//2
            if j_new==j: return -1
            if v == X[j_new-1]: return j_new-1
            return algo_iter(X, v, j, j_new, i)
        else:
            j_new = (j+j_min)//2
            if j_new==j_min: return -1
            if v == X[j_new-1]: return j_new-1
            return algo_iter(X, v, j_min, j_new, i)


def algo(X: tuple[int, ...], v: int) -> int:
    if len(X) < 1: return -1
    if v==X[0]: return 0
    if len(X) == 1: return -1
    if v==X[1]: return 1
    if v == float('inf'): return -1
    return algo_iter(X, v, 1, 1, 2)


if __name__ == "__main__":
    inf = float('inf')
    sample_input = ([2, 3, 7, 8, 9, 10, 20, 22, inf], 2)
    
    print(f"Input: {sample_input}")
    result = algo(*sample_input)
    print(f"Result: {result}")