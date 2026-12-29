nums = [3,8,1,10]
nums.append(5)
nums[1:3]
print(nums[1:3])

user = {"name": "Аня", "age": 25}
print(user["name"])
print(user.get("city"))
print(user)

for key, value in user.items():
    print(key, value)

print([n * 2 for n in nums])
print([n for n in nums if n > 4])
print([n * 2 for n in nums if n > 4])
print({n: n * 2 for n in nums})

datasets = [
    {"title": "Погода", "category": "climate", "price": 0},
    {"title": "Акции", "category": "finance", "price": 50},
    {"title": "Валюты", "category": "finance", "price": 30},
    {"title": "Осадки", "category": "climate", "price": 20},
]

print([n["title"] for n in datasets])
print([n["title"] for n in datasets if n["price"] > 0])
print({n["title"]:n["price"] for n in datasets})
print(sum([n["price"] for n in datasets if n["category"] == "finance"]))
counts = {}
for n in datasets:
    counts[n["category"]] = counts.get(n["category"], 0) + 1
print(counts)
counts2 = {}
for n in datasets:
    counts2[n["category"]] = counts2.get(n["category"], 0) + n["price"]
print(counts2)


from collections import Counter

counts = Counter(d["category"] for d in datasets)
print(counts)