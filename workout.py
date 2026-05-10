# workout tracker
# calorie per rep numbers from https://www.nutristrategy.com/caloriesburned.htm

exercises = {
    "pushups": 0.36,
    "situps": 0.25,
    "squats": 0.32,
    "lunges": 0.35,
    "jumping jacks": 0.15,
    "burpees": 0.50,
    "planks": 0.05,
    "pullups": 0.43
}

print("Workout Tracker")
print("Log your exercises and see estimated calories burned\n")
print("Exercises avialble:")
for name in exercises:
    print("  - " + name.title())

workout_log = []
adding = True

while adding:
    print("")
    pick = input("What exercise did you do? Enter in lowercase ").lower().strip()

    if pick not in exercises:
        print("Not Available. Please pick from the list above.")
        continue

    # sets
    sets = 0
    while sets <= 0:
        try:
            sets = int(input("How many sets? "))
        except ValueError:
            print("Numbers only, try again.")
            continue
        if sets <= 0:
            print("Has to be greater than 0")

    # reps
    reps = 0
    while reps <= 0:
        try:
            reps = int(input("How many Reps per set? "))
        except ValueError:
            print("Numbers only, try again.")
            continue
        if reps <= 0:
            print("Has to be more than 0")

    cal = exercises[pick] * sets * reps
    cal = round(cal, 1)
    print("  -> " + str(cal) + " cal from " + pick)

    workout_log.append([pick, sets, reps, cal])

    more = input("Add another? (y/n) ").lower()
    if more != "y":
        adding = False

# show summary of workout
if len(workout_log) == 0:
    print("Nothing logged.")
else:
    print("\n--- Workout Summary ---")
    total = 0
    for w in workout_log:
        print(w[0].title() + " - " + str(w[1]) + "x" + str(w[2]) + " = " + str(w[3]) + " cal")
        total = total + w[3]
    total = round(total, 1)
    print("Total: " + str(total) + " calories")
    print("-----------------------")

    # provide option to save to a file
    yn = input("\nSave to file? (y/n) ").lower()
    if yn == "y":
        f = open("workout_history.txt", "a")
        f.write("--- Workout ---\n")
        for w in workout_log:
            f.write(w[0].title() + ": " + str(w[1]) + " sets, " + str(w[2]) + " reps, " + str(w[3]) + " cal\n")
        f.write("Total: " + str(total) + " cal\n\n")
        f.close()
        print("Saved to workout_history.txt")

print("Done!")
