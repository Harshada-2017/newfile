import matplotlib.pyplot as plt

# Data
students = ["Amit", "Rahul", "Priya", "Sneha"]
marks = [85, 90, 78, 95]

# Bar chart
plt.bar(students, marks)

# Add title
plt.title("Student Marks")

# Add labels
plt.xlabel("Students")
plt.ylabel("Marks")

# Display graph
plt.show()