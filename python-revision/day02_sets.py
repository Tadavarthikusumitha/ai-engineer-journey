# ===== SETS =====
s = {3, 1, 2, 3, 1}
print("set:", s)                         # duplicates removed

print(type({}), type(set()))             # {} is a dict!

s.add(10)
s.discard(999)                           # no error if missing
print("after add:", s)

print("2 in s?", 2 in s)                 # O(1) lookup

names = ["amy", "raj", "amy", "li"]
print("unique:", set(names), len(set(names)))

a, b = {1, 2, 3, 4}, {3, 4, 5, 6}
print("both  &:", a & b)
print("either |:", a | b)
print("only a -:", a - b)
print("one only ^:", a ^ b)

# Speed: list vs set
import time
big_list = list(range(10_000_000))
big_set = set(big_list)

t = time.time(); 9_999_999 in big_list
print(f"list: {time.time() - t:.5f}s")

t = time.time(); 9_999_999 in big_set
print(f"set:  {time.time() - t:.5f}s")
#exercise
ml  = ["amy", "raj", "li", "tom"]
nlp = ["raj", "zoe", "tom", "sam"]
ml_set=set(ml)
nlp_set=set(nlp)
print(ml_set&nlp_set)
print(ml_set|nlp_set)
print(ml_set-nlp_set)
print(ml_set^nlp_set)
word='mississippi'
a=set()
for i in word:
    a.add(i)
print(len(a))
p='python'
t='typhoon'
p_set=set()
t_set=set()
for i in p:
    p_set.add(i)
for i in t:
    t_set.add(i)
print(p_set&t_set)
#3.4
seen=set()
nums = [4, 7, 1, 9, 7, 3, 4]   # → 7
for i in nums:
    if i in seen:
        print(i)
        break
    seen.add(i)
else:
    print("no repeats")