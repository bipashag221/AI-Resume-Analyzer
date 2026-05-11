# AI Resume Analyzer

skills = [
    "python",
    "java",
    "c",
    "c++",
    "sql",
    "dbms",
    "html",
    "css",
    "javascript",
    "oops",
    "data structures",
    "machine learning"
]

print("========== AI RESUME ANALYZER ==========\n")

# Take resume file name
file = input("Enter resume file name: ")

try:
    # Open file
    with open(file, "r") as f:
        resume = f.read().lower()

    found_skills = []
    missing_skills = []

    score = 0

    # Check skills
    for skill in skills:

        if skill in resume:
            found_skills.append(skill)
            score += 100 // len(skills)

        else:
            missing_skills.append(skill)

    # Print result
    print("\n========== RESULT ==========\n")

    print("Resume Score:", score, "%")

    print("\nSkills Found:")
    for skill in found_skills:
        print("✔", skill)

    print("\nMissing Skills:")
    for skill in missing_skills:
        print("✘", skill)

    # Resume rating
    print("\nResume Rating:")

    if score >= 80:
        print("Excellent")

    elif score >= 60:
        print("Good")

    elif score >= 40:
        print("Average")

    else:
        print("Needs Improvement")

except FileNotFoundError:
    print("File not found!")