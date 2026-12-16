nums=[5,3,8,1,9,2]
print("first number",nums[0])
print("last number",nums[-1])
# ===== LISTS =====
nums = [5, 3, 8, 1, 9, 2]

# Indexing
print("first:", nums[0])
print("last:", nums[-1])

# Slicing
print("index 1 to 3:", nums[1:4])
print("first 3:", nums[:3])
print("from index 2:", nums[2:])
print("reversed:", nums[::-1])
print("every 2nd:", nums[::2])

# Changing a list
nums.append(7)          # add to the end
print("after append:", nums)

removed = nums.pop()    # remove and return the last item
print("popped:", removed, "->", nums)

nums.insert(0, 100)     # insert at index 0
print("after insert:", nums)

nums.remove(100)        # remove first matching value
print("after remove:", nums)

# Sorting: two different ways!
new_list = sorted(nums)   # returns a NEW sorted list, original unchanged
print("sorted copy:", new_list, "| original:", nums)

nums.sort()               # sorts the SAME list in place, returns None
print("sorted in place:", nums)

# Useful built-ins
print("length:", len(nums))
print("max:", max(nums), "min:", min(nums), "sum:", sum(nums))
print("is 8 in list?", 8 in nums)
#exercise
scores = [45, 82, 67, 91, 38, 76]
print(scores[-3::])
print(scores[::-1])
print(scores[1::2])
print(scores[len(scores)//2-1:len(scores)//2+1])
#exercise 1.2
b=sorted(scores,reverse=True)
print(b[3:])
a = [3, 1, 2]
b = a.sort()
print(a)
print(b)#sorts A and returns NONE