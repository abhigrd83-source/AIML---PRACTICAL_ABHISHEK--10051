"""Practical 27
Title / Sub Topic: Predict examination outcomes using attendance and internal assessment data
Description (from supplied PDF): Write a Python program for Student Exam Performance Prediction using attendance and internal assessment scores (rule-based or simple classifier).
"""

def predict_result(attendance, internal_marks):
    if attendance >= 75 and internal_marks >= 20:
        return "Likely to pass"
    elif attendance < 75:
        return "Attendance requirement not met"
    return "Needs improvement in internal assessment"

attendance = 88
internal_marks = 24
print("Attendance:", attendance, "%")
print("Internal marks:", internal_marks, "/30")
print("Prediction:", predict_result(attendance, internal_marks))
# Sample Output:
# Attendance: 88 %
# Internal marks: 24 /30
# Prediction: Likely to pass
