def minMaxAverageList(numbers):
    numbers.sort()
    average = sum(numbers) / len(numbers)
    return {
        'min': numbers[0],
        'max': numbers[-1],
        'average': average
    }git init