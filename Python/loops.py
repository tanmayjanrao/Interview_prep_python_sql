### practising loops




numbers = [45, 12, 78, 23, 9, 56, 12, 34]


smallest = numbers[0]

for num in numbers:
    if num < smallest:
        smallest = num

count = 0

for num in numbers:
    if num == smallest:
        count += 1

print("smallest:", smallest)
print("count:", count)


# Count character occurrences

text = "programming"
char = "m"

count = 0

for ch in text:
    if ch == char:
        count += 1

print("character:", char)
print("count:", count)
