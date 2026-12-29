
#* Challenge 1 = Ask the user how many members are in their group, then use a for loop to collect each member's name. 
#* Goal:
#*      1. Read the member count and convert it to a number.
#*      2. Loop that many times using a for loop (range(count) in Python
#*      3. Store each cleaned name (trim extra spaces) and print a numbered roster at the end.
#* Example Output:
#*    1. Alex
#*   2. Sam
#*    3.Jordan

memberCount = int(input("How many members are there in your group? "))
memberNames = []

for memberNumber in range(1, memberCount + 1):
    memberName = input(f"Enter member {memberNumber}: ").strip()
    memberNames.append(memberName)

for memberNumber, memberName in enumerate(memberNames, start=1):
    print(f"{memberNumber}. {memberName}")