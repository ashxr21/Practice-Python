print("=====Difficulty: Easy Challenge 3=====")
print("==========Reverse Word Printer==========")
#* Easy (3)
#*      Reverse Word Printer
#*          Goal: Given word = "python", print each letter on its own line from last to first using a for loop (no [::-1] slicing).
#*          Focus: Stepping backward with range().

words = "python"
for letter in reversed(words):
    print(letter) 

print("==========Multiple Matcher==========")

#*Multiple Matcher
#*              Goal: Loop from 1 to 50 and print every number divisible by 3 and 5.
#*              Focus: Combining range() with if conditions.

for i in range (1, 51):
    if i % 3 == 0 and i % 5 == 0:
        print(i)

print("==========Shopping Cart Counter ")

#*Shopping Cart Counter
#*              Goal: Given items = ["apple", "bread", "apple", "milk", "apple"], count how many times "apple" appears without calling .count().
#*              Focus: Initializing a counter variable before the loop.

items = ["apple", "bread", "apple", "milk", "apple"]
appleCount = 0

for item in items:
    if item == "apple":
        appleCount += 1

print(appleCount)


print("=====Difficulty: Normal Challenge 2=====")

#*Second-Highest Score
#*          Goal: Given scores = [78, 92, 85, 92, 64, 88], find the second-highest unique score using a for loop (no sort() or sorted()).

scores = [78, 92, 85, 92, 64, 88]

best = None
second = None

for score in scores:
    if best is None or score > best:
        second = best
        best = score
    elif score != best and (second is None or score > second):
        second = score

print(f"The second highest unique score is {second}")
