# [1] Citation: 2026-Jan-14. OpenAI. (2024). ChatGPT (Version 3.5) [Large language model]. https://chat.openai.com/chat.
def HW0(A: tuple[int, ...]) -> tuple[int, list[int]]:

    if not A: return (0, []) # handle empty input case


    n = len(A)
    _len = [1] * n
    i_pr = [-1] * n # [1]

    for i, ai in enumerate(A):
        for j in range(i):
            if (A[j] < ai) and (_len[i] < 1 + _len[j]):
                _len[i] = 1 + _len[j]
                i_pr[i] = j  # [1]

    # find LIS length
    i_max = 0
    for i, li in enumerate(_len):
        if li > _len[i_max]:
            i_max = i
    LIS_len = _len[i_max]

    # BEGIN OF BLOCK CITATION HERE ------------  # [1]
    # reconstruct LIS indices recurrently following previous index
    LIS_idx = []
    while i_max > -1:
        LIS_idx.append(i_max)
        i_max = i_pr[i_max]
    LIS_idx.reverse()
    # END OF BLOCK CITATION HERE ------------  # [1]

    return (LIS_len, LIS_idx)