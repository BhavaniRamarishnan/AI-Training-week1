import os
import matplotlib.pyplot as plt
import pandas as pd

#1 Used the employees.csv from Day 3
df=pd.read_csv(r"Day3\task2\employee.csv")
print(df)

#2 Draw a bar chart of average salary per department with title, axis labels and values on the bars

avg_salary = df.groupby("department")["salary"].mean()

plt.bar(avg_salary.index, avg_salary.values, color="steelblue")
plt.title("Average Salary per Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")

# Put the value on top of each bar
for x, y in zip(avg_salary.index, avg_salary.values):
  plt.text(x, y, f"{y:.0f}", ha="center", va="bottom")

plt.savefig("avg_salary_by_department.png")
plt.close()

#3 Histogram of salaries with 5 bins 
plt.hist(df["salary"], bins=5, color="teal", edgecolor="black")
plt.title("Salary Distribution (5 Bins)")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")

plt.savefig("salary_histogram_5_bins.png")
plt.close()

#4 Draw a scatter plot of id vs salary coloured by department with a legend
for dept, group in df.groupby("department"):
  plt.scatter(group["id"], group["salary"], label=dept)

plt.title("Employee ID vs. Salary by Department")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend(title="Department")
plt.savefig("id_vs_salary_scatter.png")
plt.close()

#5 Line chart of monthly sales (Jan to Jun) with markers
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

plt.plot(months, sales, marker="o")
plt.title("Monthly Sales (Jan - Jun)")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.savefig("monthly_sales_line.png")
plt.close()