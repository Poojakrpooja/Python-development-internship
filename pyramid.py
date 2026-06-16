def pyramid_sum(N: int) -> int:
    return N * (N*N + 3*N - 1) // 3

# sample
print(pyramid_sum(3))  # 17
