import matplotlib.pyplot as plt

# Data representing sales of the company over 5 years (in millions)
years = [2019, 2020, 2021, 2022, 2023]
sales = [50, 65, 70, 85, 90]

# Create a bar chart
plt.bar(years, sales, color='skyblue')

# Add a title and labels
plt.title('Company Sales Over 5 Years')
plt.xlabel('Year')
plt.ylabel('Sales (in millions)')

# Display the bar chart
plt.show()
