#* Take a list, and write a program that prints out all the elements of the list that are less than 5.


numbers = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 95, 114]

for number in numbers:
    if number < 5:
        print(f"{number} is less than 5.")

#* Extras :
#*    1. Instead of printing the elements one by one, make a new list that has all the elements less than 5 
#*       from this list in it and print out this new list.
#*    2. Write this in one line of Python.
#*    3. Ask the user for a number and return a list that contains only elements 
#*       from the original list a that are smaller than that number given by the user.

#* Number 1 Solution:
list1 = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 95, 114]
list2 = []

for num in list1:
    if num < 5:
        list2.append(num)

print(list2)



#* Number 2 Solution:
numbers = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 95, 114]
print([num for num in numbers if num < 5])


#* Number 3 Solution:
numbers = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 95, 114]

limit = int(input("Enter a number: "))
print([num for num in numbers if num < limit])
