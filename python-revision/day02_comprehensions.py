squares = [n * n for n in range(5)]
print("squares:", squares)

evens = [n for n in range(10) if n % 2 == 0]
print("evens:", evens)

labels = ["even" if n % 2 == 0 else "odd" for n in range(5)]
print("labels:", labels)

words = ["hi", "hello", "hey"]
lengths = {w: len(w) for w in words}
print("dict:", lengths)

letters = {ch for ch in "banana"}
print("set:", letters)

grid = [[0] * 3 for _ in range(3)]
grid[0][0] = 1
print("grid:", grid)

matrix = [[1, 2], [3, 4]]
flat = [x for row in matrix for x in row]
print("flat:", flat)
#5.1
s=[ x * x   for x in range(1, 21)    if x % 2 == 0 ]
a=["ai", "python", "data", "ml", "model"]
lengs={word: len(word) for word in a  if len(word)>3 }
print(s)
print(lengs)
pp={"a": 1, "b": 2, "c": 3}
inverted={value: key for key,value in pp.items()}
print(inverted)
matrixx=[[1, 2], [3, 4], [5]]
ss=[x for row in matrixx for x in row]
print(ss)
scores = [45, 82, 67, 91, 38]
ans=["pass" if x>=50 else "fail" for x in scores]
print(ans)
sentence = "the cat and the hat"
words = sentence.split()
print(words)    # ['the', 'cat', 'and', 'the', 'hat']
print({len(w) for w in words})