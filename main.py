import numpy as np

data = np.genfromtxt('data.csv', delimiter=',', skip_header=1, usecols=(0,2,3,4))

print("Full Data:\n", data)

id = data[:,0]
age = data[:,1]
marks = data[:,2]
salary = data[:,3]

print("IDs:", id)
print("Ages:", age)

# NumPy Operations
print("Average Age:", np.mean(age))
print("Maximum Marks:", np.max(marks))
print("Minimum Salary:", np.min(salary))
print("Total Salary:", np.sum(salary))

# Sorting Marks
print("Sorted Marks:", np.sort(marks))

# Reshape Example
print("Reshape IDs:\n", id.reshape(2,3))