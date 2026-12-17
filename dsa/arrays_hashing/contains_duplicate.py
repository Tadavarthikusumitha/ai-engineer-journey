# ===== Contains Duplicate (LeetCode #217) =====
# Return True if any number appears at least twice, else False.


# ---------- Solution 1: Brute force ----------
# Time: ???   Space: ???
def solution1(nums):
    for i in range(len(nums)):
        for j in range(i+1,len(nums)):
            if nums[i]==nums[j]:
                return True
    return False
    pass


# ---------- Solution 2: Sorting ----------
# Time: ???   Space: ???
def solution2(nums):
    # sort, then compare each number with the next one
    nums_sorted=sorted(nums)
    for i in range(len(nums_sorted)-1):
        if nums_sorted[i]==nums_sorted[i+1]:
            return True
    return False

    pass


# ---------- Solution 3: Hash set ----------
# Time: ???   Space: ???
def solution3(nums):
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False
    pass


# ===== TEST INPUTS =====
tests = [
    ([1, 2, 3, 1], True),                     # duplicate at the end
    ([1, 2, 3, 4], False),                    # all unique
    ([1, 1, 1, 3, 3, 4, 3, 2, 4, 2], True),   # many duplicates
    ([], False),                              # edge case: empty list
    ([7], False),                             # edge case: one item
    ([5, 5], True),                           # edge case: two same items
    ([-1, 0, -1], True),                      # negative numbers
]

for solve in (solution1, solution2, solution3):
    print(f"--- {solve.__name__} ---")
    for nums, expected in tests:
        result = solve(nums)
        status = "✅" if result == expected else "❌"
        print(f"{status} {nums} → {result} (expected {expected})")