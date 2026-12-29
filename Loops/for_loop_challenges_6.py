#* Easy (3)
#*      Reverse Word Printer
#*          Goal: Given word = "python", print each letter on its own line from last to first using a for loop (no [::-1] slicing).
#*          Focus: Stepping backward with range().

words = "python"
for letter in reversed(words):
    print(letter) 

#*Multiple Matcher
#*              Goal: Loop from 1 to 50 and print every number divisible by 3 and 5.
#*              Focus: Combining range() with if conditions.



for i in range (1, 51):
    if i % 3 == 0 and i % 5 == 0:
        print(i)