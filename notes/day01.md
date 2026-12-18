lists:ordered, changable collection. it is the most used ds in python
nums=[1,2,3,4,kusu]
unlike array, it is like the collection of diff dtypes
we can do indexing for list.
value:   5   3   8   1   9   2
index:   0   1   2   3   4   5
neg:    -6  -5  -4  -3  -2  -1
slicing: this is like accessing, like adding or removing or getting a certain part of list
nums[0:4]-> we get values from 0 to 3
we can also keep the step size to skip values in  between.
TUPLES->it is a like a list but immutable, we cannot change values
tuples are defined in this brackets '()'
3. The "same address" trap (references)

In Python, a variable is a label that points to an object, not a box that holds a copy.

b = a → both labels point to the same list. Change one and you "change both".
To get a separate copy, use a.copy() or a[:].
DAY 2 -SETS
set holds unique items with no ordered
Checking x in set is O(1), which is instant, while x in list is O(n)
An empty set is set(). Writing {} gives you a dict.
## Revisit
- Contains Duplicate (#217): re-solve from scratch on Day 4
  - Mistakes: return False inside loop, used index i instead of nums[i]
  dictionaries- key value pairs
comprehensions: a one line way to build a list , dict or a set from loop
functions
args-> when we dont know the number of normal numbers or arguments user sends we can use *args
function kusu(*args):
  print(sum(*args))
kusu(10,20,30,40)
kwargs= acepts multiple named arguments
function kwarg(*kwargs):
  print(*kwargs)
kwarg(name=10,kusu=10)
lambda function:A lambda is a tiny function written in one line, without a name.
add= lambda a,b a+b
add(2,3)
Where lambdas are actually used

You rarely store a lambda in a variable. Their real use is as a quick throwaway function passed into another function, especially for key=