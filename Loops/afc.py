#* Step 1: Print the Fight Introduction
#* Use print() to display the welcome banner ("Welcome to the Amazing Fighting Championship!").
#* decided either by the judges' scorecards or by knockout if a fighter's health drops to 5 or below.

#* Step 2: Set Up Fighters, Health, Scores, and Rounds
#* Ask the user for two fighter names with input() and store them in fightername1 and fightername2.
#* Set fighter1health and fighter2health to 100.
#* Set fighter1_score and fighter2_score to 0 to track the judges' cumulative points across rounds.
#* Create a tuple rounds = (1, 2, 3, 4, 5) to represent the five rounds.

#* Step 3: Start the for Loop and Calculate Round Damage
#* Write for round in rounds: to repeat the fight sequence for each round.
#* Inside the loop, prompt for each fighter's absorbed damage in the current round, wrap both input() calls in int(), and save them as damage1 and damage2.
#* Subtract damage1 from fighter1health (-=) and damage2 from fighter2health (-=).
#* Print the round summary header (After Round {round}:) followed by each fighter's updated health.

#* Step 4: Check for Knockouts First
#* Still inside the loop, before scoring the round, check if either fighter was knocked out:
#* if condition: If fighter1health <= 5, print the referee stoppage announcement naming fightername2 as the knockout winner, then use break to end the loop immediately.
#* elif condition: If fighter2health <= 5, print the referee stoppage announcement naming fightername1 as the knockout winner, then use break to end the loop immediately.


#TODO:Step 5: Score the Round for the Judges
#TODO:If neither fighter was knocked out, compare damage1 and damage2 to see who took less damage in that specific round:
#TODO:if damage1 < damage2: Add 10 to fighter1_score, add 9 to fighter2_score, and print that fightername1 wins the round.
#TODO:elif damage2 < damage1: Add 10 to fighter2_score, add 9 to fighter1_score, and print that fightername2 wins the round.
#TODO:else: Add 10 to both fighter1_score and fighter2_score, and print that the round is a 10-10 draw.
#TODO:Print the updated live scorecard using {fighter1_score} and {fighter2_score}.


# TODO: Step 6: Announce the Final Decision with for ... else
# TODO: Align an else: block with the for loop (not indented inside it). This block runs only if all 5 rounds finish without hitting break.
# TODO: Print the final scorecard totals for both fighters.
# TODO: Use an if / elif / else check comparing fighter1_score and fighter2_score to declare fightername1 the winner, fightername2 the winner, or a draw.


print("\tWelcome to the Amazing Fighting Championship!🤼🥊🥋")
print("\n\tThis bout is 5 rounds in the Lightweight division,⚖️")
print("\tand the winner will be determined by the judges' scorecards,")
print("\tor by a knockout if one fighter's health drops to 5 or below.\n")

fightername1 = input("Enter the name of the first fighter: ")
fightername2 = input("Enter the name of the second fighter: ")
fighter1health = 100
fighter2health = 100
fighter1_score = 0
fighter2_score = 0
rounds = (1, 2, 3, 4, 5)


for round in rounds:
    damage1 = int(input(f"Enter the absorb damage of {fightername1} in the Round {round}: "))
    damage2 = int(input(f"Enter the absorb damage of {fightername2} in the Round {round}: "))
    fighter1health -= damage1
    fighter2health -= damage2
    print(f"After Round {round}:")
    print(f"{fightername1} health: {fighter1health}")
    print(f"{fightername2} health: {fighter2health}")

    #* Check for knockouts first
    if fighter1health <= 5:
        print(f"After Round {round}/s!, the referee calls a stop to this contest, for your winner via KNOCKOUUTT!! {fightername2}!!")
        break
    elif fighter2health <= 5:
        print(f"After Round {round}/s!, the referee calls a stop to this contest, for your winner via KNOCKOUUTT!! {fightername1}!!")
        break

    #* Judge scoring based on who took less damage in this round
    if damage1 < damage2:
        fighter1_score += 10
        fighter2_score += 9
        print(f"{fightername1} wins Round {round}!")
    elif damage2 < damage1:
        fighter2_score += 10
        fighter1_score += 9
        print(f"{fightername2} wins Round {round}!")
    else:
        fighter1_score += 10
        fighter2_score += 10
        print(f"Round {round} is a 10-10 draw!")

print(f"Judges' live scorecard: {fightername1} : {fighter1_score} - {fightername2} : {fighter2_score}")

#* Runs only if there was no knockout and all 5 rounds were completed
print("\nAfter 5 rounds, We go to the judges scorecards for the decision")
print(f"The judges scored the contest: {fighter1_score} - {fighter2_score}")
print("Your winner via unanimous decision......", end="")
if fighter1_score > fighter2_score:
    print(f"\n{fightername1}!!")
elif fighter2_score > fighter1_score:
    print(f"\n{fightername2}!!")