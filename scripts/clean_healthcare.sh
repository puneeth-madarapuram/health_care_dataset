# 1.How many patients have Cancer problem?

cancer_count = df[df["Medical Condition"] == "Cancer"].shape[0]
cancer_df = pd.DataFrame([{"Cancer Patients Count": cancer_count}])
print("Number of patients with Cancer:", cancer_count)

# 2.In which year were the most admissions made,
# and list the Date of Admission, Name, and Medical Condition of patients admitted in that year

df["Date of Admission"] = pd.to_datetime(df["Date of Admission"], errors="coerce")
df["Admission Year"] = df["Date of Admission"].dt.year
year_counts = df["Admission Year"].value_counts()

most_admissions_year = year_counts.idxmax()
most_admissions_count = year_counts.max()

print("Year with most admissions:", most_admissions_year)
print("Number of admissions in that year:", most_admissions_count)

top_year_patients = df[df["Admission Year"] == most_admissions_year][
    ["Date of Admission", "Name", "Medical Condition"]
]
print(top_year_patients.head())

# 3.List the top 5 most common Medical Conditions among patients?

top_conditions = df["Medical Condition"].value_counts().head(5).reset_index()
print("Top 5 most common Medical Conditions and their patient counts:")
print(top_conditions)

# 4. What is the average age of patients for each Medical Condition?

average_age_conditions = df.groupby("Medical Condition")["Age"].mean().reset_index()
print("Average age of patients for each Medical Condition:")
print(average_age_conditions)

# 5. how many patients are normal test_restults ?
normal_test_results_count = df[df["Test Results"] == "Normal"].shape[0]
print("Number of patients with Normal test results:", normal_test_results_count)
normal_test_results_df = pd.DataFrame([{"Normal Test Results Count": normal_test_results_count}])