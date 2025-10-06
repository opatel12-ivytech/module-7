# Author: Om Patel
# Date: 10/06/2025
# Purpose: Loop through a list of numbers and print whether each is even or odd

# List of 15 numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]

# Loop through each number in the list
for number in numbers:
    if number % 2 == 0:
        print(str(number) + " is even")
    else:
        print(str(number) + " is odd")
