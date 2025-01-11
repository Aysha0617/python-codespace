import matplotlib.pyplot as plt

# Data for grades in the class
grades = ['A', 'B', 'C', 'D']
distribution = [40, 35, 15, 10]  # Percentage distribution of grades

# Create a pie chart
plt.pie(distribution, labels=grades, autopct='%1.1f%%', colors=['#ff9999', '#66b3ff', '#99ff99', '#ffcc99'])

# Add a title
plt.title('Percentage Distribution of Grades in the Class')

# Display the pie chart
plt.show()
