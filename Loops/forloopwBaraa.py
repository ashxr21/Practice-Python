#* Python Challenge 1 - Print the 7 times table using a for loop from 1 - 10

for i in range(1, 11):
    answer1 = 7 * i
    print(f"7 x {i} = {answer1}")

#* Python Challenge 2 - Print the 7 times table using a for loop from 1 - 10 in reverse order
for i in range(10, 0, -1):
    answer2 = 7 * i
    print(f"7 x {i} = {answer2}")

#* Python Challenge 3 - Print a left alligned pyramid of stars with 6 rows using a for loop

for i in range(1, 7):
    print("*" * i)