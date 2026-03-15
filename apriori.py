from itertools import combinations

transactions = [
    ['milk', 'bread', 'butter'],
    ['bread', 'butter'],
    ['milk', 'bread'],
    ['milk', 'butter'],
    ['bread', 'butter']
]

items = set(item for transaction in transactions for item in transaction)

min_support = 2

frequent_items = {}

for i in range(1,3):
    for combo in combinations(items,i):
        count = sum(1 for transaction in transactions if set(combo).issubset(transaction))
        if count >= min_support:
            frequent_items[combo] = count

print("Frequent Itemsets:")
for k,v in frequent_items.items():
    print(k,":",v)