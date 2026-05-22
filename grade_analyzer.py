scores = [88, 45, 92, 67, 73, 95, 81, 56, 78, 100, 62, 85, 90, 38, 71]

As = 0
Bs = 0
Cs = 0
Ds = 0
Fs = 0
passing = 0
failing = 0

for score in scores:
    if score >= 90:
        As += 1
        passing += 1
    elif score >= 80:
        Bs += 1
        passing += 1
    elif score >= 70:
        Cs += 1
        passing += 1
    elif score >= 60:
        Ds += 1
        passing += 1
    else:
        Fs += 1
        failing += 1


def add_score():
    while True:
        new_score = input("Enter a score (or 'done' to finish): ").strip().lower()

        if new_score == "done":
            print(f"\nFinal average: {sum(scores)/len(scores):.1f}")
            print("Goodbye!")
            break

        try:
            score_value = int(new_score)
        except ValueError:
            print("Invalid input. Please enter a whole number or 'done'.")
            continue

        scores.append(score_value)
        print(f"Added score: {score_value}")
        print(f"Updated Average: {sum(scores)/len(scores):.1f}")


print("=== Grade Analyzer ==")
print(f"Total Number of Scores: {len(scores)}")
print(f"Average Score: {sum(scores)/len(scores):.1f}")
print(f"Highest Score: {max(scores)} \nLowest Score: {min(scores)}")
print(
    f"Passing: {passing} ({passing/len(scores)*100}%) \nFailing: {failing} ({failing/len(scores)*100}%)"
)
print(f"\nGrade Distribution: \nAs: {As} \nBs: {Bs} \nCs: {Cs} \nDs: {Ds} \nFs: {Fs}")
print("\n--- Add More Scores ---")
add_score()
