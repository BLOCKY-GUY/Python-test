grade_book = {
    "Alice": 88,
    "Bob": 92,
    "Charlie": 79,
    "Diana": 95,
    "Ethan": 84
}

print("--- Student Grade Book ---")
for name, score in grade_book.items():
    print(f"{name}: {score}")
print("-" * 26)

total_score = 0
num_students = len(grade_book)

for score in grade_book.values():
    total_score += score

class_average = total_score / num_students
print(f"Class Average: {class_average:.2f}")

highest_score_student = max(grade_book, key=grade_book.get)
highest_score = grade_book[highest_score_student]

lowest_score_student = min(grade_book, key=grade_book.get)
lowest_score = grade_book[lowest_score_student]

print(f"Top Scorer: {highest_score_student} with a score of {highest_score}")
print(f"Bottom Scorer: {lowest_score_student} with a score of {lowest_score}")
print("-" * 26)

search_name = input("Enter the name of the student you want to look up: ").strip()

student_score = grade_book.get(search_name)

if student_score is not None:
    print(f"Success! {search_name}'s score is {student_score}.")
else:
    print(f"Sorry, '{search_name}' was not found in the grade book.")