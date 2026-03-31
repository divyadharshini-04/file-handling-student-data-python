# File Integration Project
print("📂 File Handling: Write and Read Data")
# Writing to file
file = open("student_data.txt", "w")
name = input("Enter your name: ")
age = input("Enter your age: ")
dept = input("Enter your department: ")
file.write("Student Details:\n")
file.write(f"Name: {name}\n")
file.write(f"Age: {age}\n")
file.write(f"Department: {dept}\n")
file.close()
print("\n✅ Data written successfully!")

# Reading from file
file = open("student_data.txt", "r")
print("\n📖 Reading File Content:\n")
content = file.read()
print(content)
file.close()
