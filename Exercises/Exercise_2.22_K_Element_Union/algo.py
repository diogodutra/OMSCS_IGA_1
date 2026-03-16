def algo(k: int, A: tuple[int, ...], B: tuple[int, ...]) -> int:
    if k <= 0: return None
    if k > len(A) + len(B): return None
    if len(A) == 0: return B[k-1]
    if len(B) == 0: return A[k-1]

    i = min(k * len(A) // (len(A) + len(B)), len(A))
    j = min(k - i, len(B))
    if i + j != k: return None
    
    l = k
    i -= 1
    j -= 1
    _max = max(A[i], B[j])
    while l > 0:
        print(f"A[{i}]={A[i]} B[{j}]={B[j]} l={l}")
        if A[i] == B[j]:
            return A[i]
        elif A[i] > B[j]:
            i_new -= l // 2 # when i_new = -1?!?
            i_new = max(i_new, 0)
        else:
            i_new = min(i + l//2, len(A)-1)

        # if i_new < 0: return B[j_new]
        if i == i_new: break
            
        j_new = k - i_new - 2
        j_new = min(j_new, len(B)-1)
        if j_new < 0: return A[i_new]
        # if j_new >= len(B): break
        if _max < max(A[i_new], B[j_new]):
            break
        else:
            _max = max(A[i_new], B[j_new])

        l //= 2
        i = i_new
        j = j_new

    if k % 2 == 0:
        return max(A[i], B[j])
    else:
        return min(A[i], B[j])


if __name__ == "__main__":
    # sample_input = (5, [1, 1, 1, 2], [1, 1, 3, 3])
    sample_input = (6, [1, 1, 1, 2], [1, 1, 3, 3])
    
    print(f"Input: {sample_input}")
    result = algo(*sample_input)
    print(f"Result: {result}")