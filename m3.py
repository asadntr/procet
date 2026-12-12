def rearrange_by_frequency(nums: list[int]) -> list[int]:
    chastotalar = {}
    for son in nums:
        chastotalar[son] = chastotalar.get(son, 0) + 1

    saralangan = sorted(nums, key=lambda son: (-chastotalar[son], son))
    return saralangan


print(rearrange_by_frequency([4, 5, 6, 5, 4, 3, 4]))