import random

# ---------------------------------
# 1. DIE ROLL SIMULATION
# ---------------------------------
print("---- DIE ROLL SIMULATION ----")

rolls = 20
six_count = 0
one_count = 0
two_six_row = 0

previous = 0

for i in range(rolls):
    dice = random.randint(1, 6)
    print("Roll", i+1, ":", dice)

    if dice == 6:
        six_count += 1
    if dice == 1:
        one_count += 1

    if dice == 6 and previous == 6:
        two_six_row += 1

    previous = dice

print("\nTimes rolled 6:", six_count)
print("Times rolled 1:", one_count)
print("Two 6s in a row:", two_six_row)


# ---------------------------------
# 2. JUMPING JACKS WORKOUT
# ---------------------------------
print("\n---- JUMPING JACKS WORKOUT ----")

total = 100
done = 0

for i in range(10, total+1, 10):
    print("\nDo 10 jumping jacks")
    done += 10

    tired = input("Are you tired? (yes/no): ").lower()

    if tired == "yes" or tired == "y":
        skip = input("Do you want to skip remaining sets? (yes/no): ").lower()
        if skip == "yes" or skip == "y":
            print("You completed a total of", done, "jumping jacks")
            break
        else:
            print(total - done, "jumping jacks remaining")
    else:
        print(total - done, "jumping jacks remaining")

else:
    print("Congratulations! You completed the workout")