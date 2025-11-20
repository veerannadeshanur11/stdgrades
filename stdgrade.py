import sys

# If user gives 5 subject marks as command-line arguments
if len(sys.argv) == 6:
    script_name = sys.argv[0]
    m1 = float(sys.argv[1])
    m2 = float(sys.argv[2])
    m3 = float(sys.argv[3])
    m4 = float(sys.argv[4])
    m5 = float(sys.argv[5])
else:
    script_name = sys.argv[0]
    # Default subject marks
    m1, m2, m3, m4, m5 = 80, 75, 90, 85, 70
    print("No input given – using default values:")

# Calculate average
average = (m1 + m2 + m3 + m4 + m5) / 5

# Grade logic
if average >= 85:
    grade = "A"
elif average >= 70:
    grade = "B"
elif average >= 55:
    grade = "C"
elif average >= 40:
    grade = "D"
else:
    grade = "Fail"

# Output
print("Script Name:", script_name)
print("Marks:", m1, m2, m3, m4, m5)
print("Average Marks:", average)
print("Grade:", grade)
