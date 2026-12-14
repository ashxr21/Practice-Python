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

#todo: Task - Loop through the list of days and print only the working days, skipping the weekends.

days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
weekends = ["Saturday", "Sunday"]

for day in days:
    if day in weekends:
        continue  # Skip weekends
    print(f"Working day: {day}")

#todo: Task - Scan emails to block unsafe data from entering your system
emails = [
    "mikewazowski55@gmail.com",
    "lightningmcqueen97@gmail.com",
    "UNKNOWN USER;",
    "dobronx@outlook.com"
]

for email in emails:
    if ";" in email:
        print(f"SQL Injection attempt detected in email: {email}. Hacker Attack!. Stopping the processing of further emails.")
        break # Stop processing further emails due to security concern
    elif "@" not in email:
        print(f"Invalid email format detected: {email}. Security concern!. Stopping the processing of further emails.")
        break  # Stop processing further emails due to security concern
    elif email.upper() == "UNKNOWN USER":
        print(f"SQL Injection attempt detected in email: {email}. Hacker Attack!. Stopping the processing of further emails.")
        break  # Stop processing further emails due to security concern
    print(f"Processing email: {email}")