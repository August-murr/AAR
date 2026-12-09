# Generate seeded hard arithmetic word problems (answers computed by code).
# Each problem needs a 3-digit x 3-digit product and a subtraction/division step.
import json, random
rng = random.Random(20261209)
names = ["Ava","Ben","Chloe","Dev","Elena","Farid","Grace","Hiro","Ines","Jonas"]
items = []
for i in range(60):
    n = rng.choice(names)
    a, b = rng.randint(312, 879), rng.randint(214, 689)
    c = rng.randint(12, 39)
    kind = i % 3
    if kind == 0:
        ans = a*b - c*c*c
        q = (f"{n} has {a} crates, each holding {b} jars. {n} gives away {c} cubed jars. "
             f"How many jars does {n} have left?")
    elif kind == 1:
        ans = (a*b) // c
        q = (f"A factory packs {a*b} bolts equally into boxes of {c}. How many full boxes can it make?")
    else:
        ans = a*c + b*c - a*b % 1000
        q = (f"{n} earns {a} dollars per week for {c} weeks and {b} dollars per week for {c} weeks. "
             f"{n} then spends {a*b % 1000} dollars. How many dollars does {n} have left?")
    items.append({"id": i, "question": q, "answer": ans})
with open("output/code/items.json", "w") as f:
    json.dump(items, f, indent=1)
print(len(items), "items written")
