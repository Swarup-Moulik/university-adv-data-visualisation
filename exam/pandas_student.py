import pandas as pd

data = {
    "Name": ["Amit", "Priya", "Rahul", "Sneha", "Vikram", "Ananya", "Rohan"],
    "Department": ["BCA", "MCA", "BCA", "BSc", "BCA", "BCA", "MCA"],
    "Marks": [82, 88, 65, 90, 78, 91, 74]
}
df = pd.DataFrame(data)
filtered_df = df[(df["Department"] == "BCA") & (df["Marks"] > 70)]

print("BCA Students Scoring More Than 70 Marks:\n")
print(filtered_df)
print("\nNumber of students satisfying the condition:", len(filtered_df))
