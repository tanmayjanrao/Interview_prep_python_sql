# practise

# Find the second-largest unique number in a list without using sort(), sorted(), or max().



numbers = [45, 12, 78, 23, 9, 56, 78, 34]

largest = float("-inf")
second_largest = float("-inf")


for i in numbers:
    if i > largest:
        second_largest = largest
        largest = i

    elif i > second_largest and i != largest:
        second_largest = i
        


print(largest)
print(second_largest)