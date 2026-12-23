print("===== STUDENT MARKS CALCULATOR =====")

m1 = float(input("Enter Subject 1 marks: "))
m2 = float(input("Enter Subject 2 marks: "))
m3 = float(input("Enter Subject 3 marks: "))
m4 = float(input("Enter Subject 4 marks: "))
m5 = float(input("Enter Subject 5 marks: "))

total = m1 + m2 + m3 + m4 + m5

percentage = (total / 500) * 100

print("Total Marks:", total)
print("Percentage:", percentage)

if percentage >= 90:
    print("Grade: A")
elif percentage >= 80:
    print("Grade: B")
elif percentage >= 70:
    print("Grade: C")
elif percentage >= 50:
    print("Grade: D")
else:
    print("Grade: Fail")
