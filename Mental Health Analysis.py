import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Setup
sns.set(style="whitegrid")

df = pd.read_csv('data/mental_health.csv')


# Derived metrics
df['Overworked'] = df['Work_Hours_Per_Week'] > 50
df['Sleep_Deprived'] = df['Sleep_Hours'] < 6
df['High_Stress'] = df['Stress_Level'] >= 7

# KPI calculations
stress_by_dept = df.groupby('Department')['Stress_Level'].mean().sort_values()
mental_health_rate = df['Has_Mental_Health_Issues'].mean()
overworked_rate = df['Overworked'].mean()
satisfaction_by_remote = df.groupby('Remote_Work')['Job_Satisfaction'].mean()
correlation = df[['Stress_Level', 'Sleep_Hours']].corr().iloc[0, 1]

# Visualization 1: Stress by Department
plt.figure(figsize=(8, 5))
sns.barplot(x=stress_by_dept.index, y=stress_by_dept.values, palette='Reds')
plt.title("Average Stress Level by Department")
plt.ylabel("Stress Level (1-10)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("stress_level_by_department.png")
plt.close()

# Visualization 2: Job Satisfaction vs Remote Work
plt.figure(figsize=(6, 5))
sns.boxplot(x='Remote_Work', y='Job_Satisfaction', data=df, palette='Set2')
plt.title("Job Satisfaction vs Remote Work")
plt.tight_layout()
plt.savefig("job_satisfaction_by_remote_work.png")
plt.close()

# Visualization 3: Sleep vs Stress
plt.figure(figsize=(8, 5))
sns.scatterplot(x='Sleep_Hours', y='Stress_Level', data=df, hue='Department')
plt.title("Stress Level vs Sleep Hours")
plt.tight_layout()
plt.savefig("stress_vs_sleep.png")
plt.close()

# Visualization 4: Overwork vs Mental Health
plt.figure(figsize=(6, 5))
sns.barplot(x='Overworked', y='Has_Mental_Health_Issues', data=df, palette='coolwarm')
plt.title("Overwork vs Mental Health Issues")
plt.ylabel("Proportion with Mental Health Issues")
plt.tight_layout()
plt.savefig("overworked_vs_mental_health.png")
plt.close()

# Summary Output
summary = {
    "Avg Stress Level": round(df['Stress_Level'].mean(), 2),
    "Mental Health Issue Rate": round(mental_health_rate, 2),
    "Overworked Employee Rate": round(overworked_rate, 2),
    "Correlation (Stress ↔ Sleep Hours)": round(correlation, 2),
    "Avg Job Satisfaction (Remote)": round(satisfaction_by_remote['Yes'], 2),
    "Avg Job Satisfaction (On-site)": round(satisfaction_by_remote['No'], 2)
}

print("------ KPI SUMMARY ------")
for k, v in summary.items():
    print(f"{k}: {v}")
