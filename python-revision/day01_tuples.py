# ===== TUPLES =====
point = (3, 4)
print("point:", point, "| x =", point[0])

# point[0] = 10   # ❌ uncomment this line to see the error, then comment it back

single = (5,)     # a 1-item tuple NEEDS the comma
not_tuple = (5)   # this is just the number 5
print(type(single), type(not_tuple))

# ===== UNPACKING =====
x, y = point
print("x:", x, "y:", y)

# swap without a temp variable
a, b = 1, 2
a, b = b, a
print("swapped:", a, b)

# star unpacking: grab "the rest"
first, *rest = [10, 20, 30, 40]
print("first:", first, "rest:", rest)

*start, last = [10, 20, 30, 40]
print("start:", start, "last:", last)

# unpacking in a loop (very common!)
students = [("amy", 72), ("raj", 55), ("li", 64)]
for name, grade in students:
    print(f"{name} scored {grade}")

# enumerate gives (index, value) pairs
for i, name in enumerate(["amy", "raj", "li"]):
    print(i, name)

# ===== REFERENCES: THE "SAME ADDRESS" TRAP =====
a = [1, 2, 3]
b = a                 # same list, two labels
b.append(4)
print("a:", a, "| b:", b)
print("same object?", a is b)

c = a.copy()          # a NEW separate list
c.append(99)
print("a:", a, "| c:", c)
print("same object?", a is c)

# == checks VALUES, is checks SAME OBJECT
x = [1, 2]
y = [1, 2]
print("x == y:", x == y)   # same values?
print("x is y:", x is y)   # same object?
#exercise 2.1
scores = [90, 85, 77, 60, 52]
top,*rest=scores
print(top,*rest);
left="start"
right="end"
left,right=right,left
print(left,right)
cities = [("London", 9.0), ("Manchester", 2.8), ("Birmingham", 2.9)]
for city, pop in cities:
    print(f"{city} has {pop} million people")
for i, (city,pop) in enumerate(cities,start=1):
    print(f"{i}.{city}")
original = [1, 2, 3]
alias = original
clone = original[:]

alias.append(4)
clone.append(5)

print(original)          # prediction?
print(alias)             # prediction?
print(clone)             # prediction?
print(original is alias) # prediction?
print(original is clone) # prediction?
print(original == alias) # prediction?
grid = [[0] * 3] * 3
grid[0][0] = 1
print(grid)