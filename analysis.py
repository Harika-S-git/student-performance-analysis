import pandas as pd

# Read student data
data = pd.read_csv("data.csv")

# Calculate average marks for each student
data["Average"] = data[["Maths", "Science", "English"]].mean(axis=1)

# Find top performer
top_student = data.loc[data["Average"].idxmax()]

# Pass/Fail (pass if average >= 60)
data["Result"] = data["Average"].apply(lambda x: "Pass" if x >= 60 else "Fail")

# Display results
print("\nStudent Performance Analysis\n")
print(data[["Name", "Average", "Result"]])

print("\nTop Performer:")
print(top_student["Name"], "-", round(top_student["Average"], 2))
