import pandas as pd
df=pd.read_csv("./data/healthcare_dataset.csv")

# 1.Top 5 patients with the highest number of visits?
top_patients = df["Name"].value_counts().head(5).reset_index()
print("Top 5 patients with the highest number of visits:")
print(top_patients)


top_patients.to_csv("./reports/exports/top_5_patients.csv", index=True)

# 2.In which year were the most admissions made, 
# and list the Date of Admission, Name, and Medical Condition of patients admitted in that year?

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
top_year_patients.to_csv("./reports/exports/most_admissions_year_details.csv", index=False)

# 3.List the top 5 most common Medical Conditions among patients?

top_conditions = df["Medical Condition"].value_counts().head(5).reset_index()
print("Top 5 most common Medical Conditions and their patient counts:")
print(top_conditions)

top_conditions.to_csv("./reports/exports/top_5_medical_conditions.csv", index=True)

# 4. top 3 hospitals with the highest number of patients admitted?
top_hospitals = df["Hospital"].value_counts().head(3).reset_index()
print("Top 3 hospitals with the highest number of patients admitted:")
print(top_hospitals)

top_hospitals.to_csv("./reports/exports/top_3_hospitals.csv", index=True)

# 5. how many patients are normal test_restults ?

normal_test_results_count = df[df["Test Results"] == "Normal"].shape[0]
print("Number of patients with Normal test results:", normal_test_results_count)
normal_test_results_df = pd.DataFrame([{"Normal Test Results Count": normal_test_results_count}])

normal_test_results_df.to_csv("./reports/exports/normal_test_results_count.csv", index=False)


# 6. Top 5 madical conditions with the highest number of patients having abnormal test results?
abnormal_conditions = df[df["Test Results"] == "Abnormal"]["Medical Condition"].value_counts().head(5).reset_index()
print("Top 5 medical conditions with the highest number of patients having abnormal test results:")
print(abnormal_conditions)

abnormal_conditions.to_csv("./reports/exports/top_5_abnormal_conditions.csv", index=True)


# 7. Total Billing Amount for all year wise?
df["Billing Amount"] = pd.to_numeric(df["Billing Amount"], errors="coerce").fillna(0)
yearly_billing = df.groupby("Admission Year")["Billing Amount"].sum().reset_index()
print("Total Billing Amount for all years:")
print(yearly_billing)
yearly_billing.to_csv("./reports/exports/yearly_billing_amount.csv", index=False)






