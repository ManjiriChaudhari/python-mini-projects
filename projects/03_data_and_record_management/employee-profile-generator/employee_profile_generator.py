# Build an Employee Profile Generator

first_name = "John"
last_name = "Doe"
full_name = f"{first_name} {last_name}"

address = "123 Main Street"
address += ", Apartment 4B"

employee_age = 28
experience_years = 5
position = "Data Analyst"
salary = 75000
employee_code = "DEV-2026-JD-001"

employee_info = f"{full_name} is {employee_age} years old"
experience_info = f"Experience: {experience_years} years"

employee_card = (
    f"Employee: {full_name} | "
    f"Age: {employee_age} | "
    f"Position: {position} | "
    f"Salary: ${salary}"
)

department = employee_code[:3]
year_code = employee_code[4:8]
initials = employee_code[9:11]

print(employee_info)
print(experience_info)
print(employee_card)

print("\nEmployee Code Details")
print(f"Department: {department}")
print(f"Year: {year_code}")
print(f"Initials: {initials}")
