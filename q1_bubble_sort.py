numbers = [12, 7, 5, 19, 8, 3]

comparisons = 0
swaps = 0

for i in range(len(numbers)):
    for j in range(len(numbers) - i - 1):
        comparisons += 1

        if numbers[j] > numbers[j + 1]:
            numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
            swaps += 1

print("Sorted array:", numbers)
print("Number of comparisons:", comparisons)
print("Number of swaps:", swaps)
