numbers = [7, 15, 22, 7, 15, 9, 22, 7, 3, 5, 9, 12, 22, 7]

count = {}

for number in numbers:
    if number in count:
        count[number] += 1
    else:
        count[number] = 1

duplicates = []

for number in count:
    if count[number] > 1:
        duplicates.append([number, count[number]])

duplicates.sort(key=lambda item: item[1], reverse=True)

print("Duplicate numbers in descending order of frequency:")

for item in duplicates:
    print(item[0], ":", item[1])
