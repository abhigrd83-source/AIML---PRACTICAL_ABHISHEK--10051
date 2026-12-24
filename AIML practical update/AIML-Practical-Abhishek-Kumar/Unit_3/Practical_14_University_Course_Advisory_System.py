"""Practical 14
Title / Sub Topic: Recommend elective courses based on student interests and skills
Description (from supplied PDF): Write a Python program for a University Course Advisory system that recommends elective courses based on student interests.
"""

courses = {
    "Artificial Intelligence": {"python", "logic", "problem solving"},
    "Data Science": {"python", "statistics", "data analysis"},
    "Cyber Security": {"networking", "security", "programming"},
    "Web Development": {"html", "css", "javascript"}
}

interests = {"python", "statistics", "data analysis"}

scores = {}
for course, skills in courses.items():
    scores[course] = len(interests.intersection(skills))

print("Recommended elective courses:")
for course, score in sorted(scores.items(), key=lambda item: item[1], reverse=True):
    if score > 0:
        print(f"{course}: {score} matching interests")
# Sample Output:
# Recommended elective courses:
# Data Science: 3 matching interests
# Artificial Intelligence: 1 matching interests
