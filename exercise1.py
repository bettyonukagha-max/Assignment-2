# Function to calculate average
def calculate_average(scores_list):

    total = 0

    for score in scores_list:
        total += score

    average = total / len(scores_list)

    return average


# Function to determine grade
def get_grade(average):

    if average >= 90:
        return "A - Excellent"

    elif average >= 80:
        return "B - Very Good"

    elif average >= 70:
        return "C - Good"

    elif average >= 60:
        return "D - Fair"

    else:
        return "F - Fail"


# Function to rank students
def rank_students(student_data):

    results = []

    # Calculate average and grade
    for student in student_data:

        name = student[0]
        scores = student[1]

        average = calculate_average(scores)
        grade = get_grade(average)

        results.append([name, average, grade])

    # Sort using nested loops
    for i in range(len(results)):

        for j in range(i + 1, len(results)):

            if results[j][1] > results[i][1]:

                temp = results[i]
                results[i] = results[j]
                results[j] = temp

    # Print ranking table
    print("\nSTUDENT RANKING")
    print("-" * 50)
    print("Pos\tName\t\tAverage\tGrade")
    print("-" * 50)

    position = 1

    for student in results:

        print(position, "\t",
              student[0], "\t\t",
              round(student[1], 2), "\t",
              student[2])

        position += 1


# Student data
students = [
    ("John", [70, 80, 90, 85]),
    ("Mary", [95, 92, 91, 96]),
    ("Gift", [80, 75, 70, 90]),
    ("Peter", [60, 65, 70, 75]),
    ("Grace", [88, 85, 90, 87])
]

# Run program
rank_students(students)