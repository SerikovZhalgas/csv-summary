datasets = [
    {"title": "Погода", "category": "climate", "price": 0},
    {"title": "Акции", "category": "finance", "price": 50},
    {"title": "Валюты", "category": "finance", "price": 30},
    {"title": "Осадки", "category": "climate", "price": 20},
]

def group_titles(datasets):
    groups  = {}
    for d in datasets:
        groups.setdefault(d["category"], []).append(d["title"])
    return groups
print(group_titles(datasets))

def filter_datasets(datasets, category=None, max_price=None):
    filtered_datasets = []
    for d in datasets:
        if category is not None and d["category"] != category:
            continue
        if max_price is not None and d["price"] > max_price:
            continue
        filtered_datasets.append(d)
    return filtered_datasets
print(filter_datasets(datasets, max_price=0))
print(filter_datasets(datasets, category="finance"))
print(filter_datasets(datasets, category="finance", max_price=30))
print(filter_datasets(datasets, max_price=40))

def top_expensive(datasets, limit=2):
    sorted_datasets = sorted(datasets, key=lambda d: d["price"], reverse=True)
    first_expensive = sorted_datasets[:limit]
    return [d.get("title") for d in first_expensive]
print(top_expensive(datasets))
