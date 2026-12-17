ages = {"amy": 25, "raj": 30}

ages["zoe"] = 22
ages["amy"] = 26
print(ages)

print(ages["raj"])
print(ages.get("bob"))
print(ages.get("bob", 0))
print("amy" in ages)

del ages["zoe"]
print(ages)

for name in ages:
    print("key:", name)

for name, age in ages.items():
    print(name, "is", age)

print(list(ages.keys()), list(ages.values()))

word = "banana"
count = {}
for ch in word:
    count[ch] = count.get(ch, 0) + 1
print(count)

from collections import Counter
print(Counter(word))

#exercise 4.1
sentence=" cat and  hat and the bat"
sen=sentence.split()
countt={}
for i in sen:
    countt[i]=countt.get(i,0)+1
print(countt)
best=max(countt,key=countt.get)
print(best,countt[best])
#4.3 inverting a dict
d = {"a": 1, "b": 2, "c": 3}
inverted = {}
for key, value in d.items():
    inverted[value] = key
print(inverted)   # {1: 'a', 2: 'b', 3: 'c'}
#4.4 anagrams
a='rat'
b='tar'
if sorted(a)==sorted(b):
    print('yes')
else: print('no')
#4.4 anagrams 
c1={}
c2={}
for i in a:
    c1[i]=c1.get(i,0)+1
for i in b:
    c2[i]=c2.get(i,0)+1
if c1==c2:
    print('yes')
    print(c1,c2)
else: print('no')