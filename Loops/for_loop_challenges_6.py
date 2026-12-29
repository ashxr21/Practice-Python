#* Easy (3)
#*      Reverse Word Printer
#*          Goal: Given word = "python", print each letter on its own line from last to first using a for loop (no [::-1] slicing).
#*          Focus: Stepping backward with range().

words = "python"
for letter in reversed(words):
    print(letter) 