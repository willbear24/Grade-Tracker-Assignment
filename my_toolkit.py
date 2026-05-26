import math


def calculate_average(numbers):
    return sum(numbers) / len(numbers)


def find_max_and_min(numbers):
    return max(numbers), min(numbers)


def count_occurrences(items, target):
    count = 0
    for item in items:
        if item == target:
            count += 1
    return count


def is_palindrome(text):
    if text.lower() == text[::-1].lower():
        return True
    else:
        return False


def create_report(title, scores):
    average = calculate_average(scores)
    max_score, min_score = find_max_and_min(scores)

    return (
        f"{title}\n"
        f"Average Score: {average:.2f}\n"
        f"Max Score: {max_score}\n"
        f"Min Score: {min_score}"
    )


# Test Section

if __name__ == "__main__":
    # Test each function
    test_scores = [85, 92, 78, 95, 88, 70, 93]

    print(f"Average: {calculate_average(test_scores):.2f}")
    print(f"Max/Min: {find_max_and_min(test_scores)}")
    print(f"Count of 85: {count_occurrences(test_scores, 85)}")
    print(f"'racecar' palindrome: {is_palindrome('racecar')}")
    print(f"'hello' palindrome: {is_palindrome('hello')}")
    print()
    print(create_report("Class Scores", test_scores))
