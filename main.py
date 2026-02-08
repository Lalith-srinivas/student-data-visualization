import matplotlib.pyplot as plt
import pandas as pd

data = {
    "Name": ["Asha","Ravi","Meena","John","Kiran"],
    "Age": [20,21,19,22,20],
    "Marks": [85,78,90,88,76]
}

df = pd.DataFrame(data)

plt.figure(figsize=(8,7))

plt.subplot(2,2,1)
plt.grid(True)
plt.title("Student Marks")
plt.xlabel("Name")
plt.ylabel("Marks")
plt.plot(df["Name"],df["Marks"],marker="o")

plt.subplot(2,2,2)
plt.grid(True)
plt.title("Student Marks Bar")
plt.xlabel("Name")
plt.ylabel("Marks")
plt.bar(df["Name"],df["Marks"])

plt.subplot(2,2,3)
plt.grid(True)
plt.title("Student Marks scatter")
plt.xlabel("Age")
plt.ylabel("Marks")
plt.scatter(df["Age"],df["Marks"])

plt.subplot(2,2,4)
plt.grid(True)
plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.hist(df["Marks"])

plt.tight_layout()
plt.savefig("student_dashboard.png")
plt.show()