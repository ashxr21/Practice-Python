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

#*For - else statement - It is used in conjunction with a for loop to specify a block of code that should be executed when the loop completes normally, without encountering a break statement.
#todo: Task - Check for missing names in a list 
names = ["John", "Jane", "Asher", "Jack", "Jill"]
for name in names:
    if name is None:
        print("Missing name detected.")
        break  # Stop processing further names due to missing data
else:
    print("All names are present.")

#todo: Task - Check if all files are csv files
files = ["salary.csv", "department.csv", "data.txt","employees.csv", "report.pdf"]
for file in files:
    if not file.endswith(".csv"):
        print(f"Non-CSV file/s detected. Stopping the processing of further files.")
        break # Not all files wil be printed, you can just say "Non-CSV file/s detected, stopping the processing of further files." and not print the file name. 
else:
    print("All files are CSV files.") # Do not pair a continue statement with an else statement, it just skips an iteration and does not exit the loop, so the else block will still execute even if a continue statement is encountered.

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


#* Python Challenge 4 - Check whether any file name appears more than once in the list of files, 
#* Print "Duplicate Found" if duplicate exist and otherwise print "All files are unique"

file_list = ["report.csv", "data.xlsx", "summary.docx", "report.csv", "data.csv"]

for file in file_list:
    if file_list.count(file) > 1:
        print("Duplicate Found")
        break  # Stop processing further files due to duplicate found
else:
    print("All files are unique")