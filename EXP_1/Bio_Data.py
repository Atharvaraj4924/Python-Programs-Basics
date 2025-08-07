# Biodata Program in Python

# Personal Information
name = "Atharvaraj Mali"
age = 20
gender = "Male"
dob = "4th Septmber 2004"
address = "Sangli, Maharashtra, India"
email = "atharva@example.com"
phone = "+91-987****10"

# Educational Information
college = "Rajarambapu Institute of Technology"
department = "Electronics and Telecommunication"
year = "Third Year"
cgpa = 9.2

# Skills
skills = ["Python", "C", "Embedded Systems", "Web Development"]

# Displaying the biodata
print("----- Biodata -----")
print("Name       :", name)
print("Age        :", age)
print("Gender     :", gender)
print("Date of Birth:", dob)
print("Address    :", address)
print("Email      :", email)
print("Phone      :", phone)

print("\n-- Education --")
print("College     :", college)
print("Department  :", department)
print("Year        :", year)
print("CGPA        :", cgpa)

print("\n-- Skills --")
for skill in skills:
    print("-", skill)
