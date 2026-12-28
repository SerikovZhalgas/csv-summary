def summarize(numbers):
    if not numbers:
        return None

    return {
        'min': min(numbers),
        'max': max(numbers),
        'average': sum(numbers) / len(numbers),
    }

print(summarize([3, 8, 1, 10]))
print(summarize([]))