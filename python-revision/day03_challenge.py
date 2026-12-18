records = [
    ("amy", "ML", 72), ("raj", "NLP", 55), ("li", "ML", 64),
    ("tom", "NLP", 81), ("zoe", "ML", 48), ("sam", "NLP", 90),
]

passed = {}
count = {}

for name, module, marks in records:
    if module not in count:
        count[module] = []
    count[module].append(marks)

    if marks >= 60:
        if module not in passed:
            passed[module] = []
        passed[module].append(name)

print(passed)

averages = {i: round(sum(count[i]) / len(count[i]), 1) for i in count}
print(averages)