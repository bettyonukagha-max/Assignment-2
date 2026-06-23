# Today's date (hardcoded)
TODAY_DAY = 22
TODAY_MONTH = 6
TODAY_YEAR = 2026


# Function to analyze age
def analyze_age(dob_tuple):

    day, month, year = dob_tuple

    years = TODAY_YEAR - year
    months = TODAY_MONTH - month
    days = TODAY_DAY - day

    # Adjust if days are negative
    if days < 0:
        days += 30
        months -= 1

    # Adjust if months are negative
    if months < 0:
        months += 12
        years -= 1

    # Determine life stage
    if years <= 12:
        stage = "Child"

    elif years <= 19:
        stage = "Teen"

    elif years <= 35:
        stage = "Young Adult"

    elif years <= 59:
        stage = "Adult"

    else:
        stage = "Senior"

    report = f"""
Age Report
-----------
Age: {years} years, {months} months, {days} days
Life Stage: {stage}
"""

    return report


# Function to compare ages
def compare_ages(person_list):

    oldest_name = ""
    oldest_year = 9999

    youngest_name = ""
    youngest_year = 0

    for person in person_list:

        name = person[0]
        dob = person[1]

        year = dob[2]

        if year < oldest_year:
            oldest_year = year
            oldest_name = name

        if year > youngest_year:
            youngest_year = year
            youngest_name = name

    print("\nOldest Person:", oldest_name)
    print("Youngest Person:", youngest_name)


# Family members
family = [
    ("Dad", (5, 5, 1970)),
    ("Mum", (12, 8, 1975)),
    ("Brother", (10, 3, 2000)),
    ("Gift", (15, 8, 2004)),
    ("Sister", (20, 11, 2012))
]


# Display reports
for person in family:

    print("\nName:", person[0])

    report = analyze_age(person[1])

    print(report)


# Find oldest and youngest
compare_ages(family)