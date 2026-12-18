def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(greet("Amy"))
print(greet("Raj", "Hi"))
print(greet(greeting="Hey", name="Li"))

def total(*args):
    print("args:", args)
    return sum(args)

print(total(1, 2, 3))

def profile(**kwargs):
    print("kwargs:", kwargs)
    for key, value in kwargs.items():
        print(key, "=", value)

profile(name="Amy", age=25, city="London")

square = lambda x: x * x
print(square(5))

students = [("amy", 72), ("raj", 55), ("li", 64)]
print(sorted(students, key=lambda s: s[1]))
print(sorted(students, key=lambda s: s[1], reverse=True))

words = ["banana", "kiwi", "apple"]
print(sorted(words, key=len))

def add_item(item, box=[]):
    box.append(item)
    return box

print(add_item("a"))
print(add_item("b"))
#6.1
def power(base,exp=2):
    print(base**exp)
power(3)
power(2,5)
def average(*nums):
    print(sum(nums)/len(nums))
average(10,20,30)
average(1,2)
students = [("amy", 72), ("raj", 55), ("li", 64), ("tom", 81)]
print(sorted(students,key=lambda students:students[1],reverse=True))
sub=["python", "ai", "data", "ml"]
print(sorted(sub,key=lambda sub:len(sub)))
def describe(**info):
    for key, values in info.items():
        print(key,':',values)
describe(name="Amy", course="MSc AI")