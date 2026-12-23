has_student_id = True
score = 75

if has_student_id :
    if score >= 50:
        print("Certificate Approved.")
    else:
        print("Student did not pass the exam.")
else:
    print("Student ID is required.")