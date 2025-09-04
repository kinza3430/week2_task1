import pandas as pd

# Load CSV file
df = pd.read_csv("results.csv")

# Step 1: Group data by Name & Roll No
student_results = df.groupby(["Name", "Roll No"])["Marks"].agg(["sum", "mean"]).reset_index()

# Step 2: Rename columns
student_results.rename(columns={"sum": "Total Marks", "mean": "Percentage"}, inplace=True)

# Step 3: Assign Grades
def assign_grade(pct):
    if pct >= 90:
        return "A+"
    elif pct >= 80:
        return "A"
    elif pct >= 70:
        return "B"
    elif pct >= 60:
        return "C"
    else:
        return "F"

student_results["Grade"] = student_results["Percentage"].apply(assign_grade)

# Step 4: Display Top 5 Students by Percentage
top_students = student_results.sort_values(by="Percentage", ascending=False).head(5)

print("📊 Top 5 Students by Percentage:\n")
print(top_students)

# Step 5: Save results into new CSV
student_results.to_csv("final_results.csv", index=False)
print("\n✅ Final analyzed results saved to 'final_results.csv'")
