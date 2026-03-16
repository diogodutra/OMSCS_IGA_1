from typing import TypeVar
from collections import Counter

T = TypeVar("T")

# def algo_iter(X: tuple[T, ...],
#               ) -> tuple[tuple[T, ...], T, dict]:
#     n = len(X)
#     if n == 1:
#         return X[0], {X[0]: 1}
#     n = n//2
#     majL, dictL = algo_iter(X[:n])
#     majR, dictR = algo_iter(X[n:])
#     dictY = dict(Counter(dictL) + Counter(dictR))
#     majY = None
#     if majL is not None:
#         if dictY[majL] > n:
#             majY = majL
#     if majR is not None:
#         if dictY[majR] > n:
#             majY = majR
#     return majY, dictY

def algo_iter(X: tuple[T, ...]) -> T:
    n = len(X)
    if n == 1:
        return X[0]
    n = n//2
    majL = algo_iter(X[:n])
    majR = algo_iter(X[n:])
    majY = None
    if majL is not None:
        if X.count(majL) > n:
            majY = majL
    if majR is not None:
        if X.count(majR) > n:
            majY = majR
    return majY


def algo(X: tuple[T, ...]) -> T:
    n = len(X)
    if n == 0: return None
    if n == 1: return X[0]
    return algo_iter(X)


if __name__ == "__main__":
    # sample_input = ([1, 1, 1, 2, 3, 4, 5, 6],)
    sample_input = ([1, 1, 1, 2, 1, 1, 3, 3],)
    
    print(f"Input: {sample_input}")
    result = algo(*sample_input)
    print(f"Result: {result}")