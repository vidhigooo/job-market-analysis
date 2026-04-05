import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import re

# -------------------------------
# GLOBAL STYLE SETTINGS 🔥
# -------------------------------
sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)
plt.rcParams["font.size"] = 10

# -------------------------------
# LOAD DATA
# -------------------------------
df = pd.read_csv("clean_jobs.csv")

print("Dataset Loaded ")


skills_list = [
    "python", "java", "c++", "javascript", "react", "node", "node.js",
    "sql", "mysql", "mongodb", "aws", "azure", "docker", "kubernetes",
    "html", "css", "typescript", "pandas", "numpy", "machine learning",
    "deep learning", "excel", "power bi"
]

# -------------------------------
# EXTRACT SKILLS
# -------------------------------
def extract_skills(text):
    text = str(text).lower()
    found_skills = []

    for skill in skills_list:
        if skill in text:
            found_skills.append(skill)

    return list(set(found_skills))  # remove duplicates

df['combined_text'] = df['title'] + " " + df['company']

df['skills'] = df['combined_text'].apply(extract_skills)

print("\n📊 KPI SUMMARY\n")

print("Total Jobs:", len(df))

print("Top Hiring City:", df['location'].value_counts().idxmax())

print("Most Common Role:", df['title'].value_counts().idxmax())

# Skills KPI
all_skills = []
for skills in df['skills']:
    all_skills.extend(skills)

if len(all_skills) > 0:
    print("Top Skill:", pd.Series(all_skills).value_counts().idxmax())

# Salary KPI
if 'avg_salary' in df.columns:
    print("Average Salary:", round(df['avg_salary'].mean(), 2))

# Work Type KPI
print("\nWork Type Distribution (%):")
print((df['work_type'].value_counts(normalize=True) * 100).round(2))
# -------------------------------
# FLATTEN SKILLS
# -------------------------------
all_skills = []

for skills in df['skills']:
    all_skills.extend(skills)

skill_counts = pd.Series(all_skills).value_counts().head(10)

# -------------------------------
# PLOT TOP SKILLS 🔥
# -------------------------------
plt.figure()
sns.barplot(x=skill_counts.values, y=skill_counts.index)
plt.title("Top In-Demand Skills", fontsize=14, weight='bold')
plt.xlabel("Count")
plt.ylabel("Skill")
plt.tight_layout()
plt.show()

# -------------------------------
# TOP HIRING CITIES
# -------------------------------
top_cities = df['location'].value_counts().head(10)

plt.figure()
sns.barplot(x=top_cities.values, y=top_cities.index)
plt.title("Top Hiring Cities", fontsize=14, weight='bold')
plt.xlabel("Number of Jobs")
plt.ylabel("City")
plt.tight_layout()
plt.show()

# -------------------------------
# TOP JOB ROLES
# -------------------------------
top_roles = df['title'].value_counts().head(10)

plt.figure()
sns.barplot(x=top_roles.values, y=top_roles.index)
plt.title("Top Job Roles", fontsize=14, weight='bold')
plt.xlabel("Number of Jobs")
plt.ylabel("Role")
plt.tight_layout()
plt.show()

# -------------------------------
# WORK TYPE DISTRIBUTION
# -------------------------------
work_type_counts = df['work_type'].value_counts()

plt.figure()
plt.pie(work_type_counts, labels=work_type_counts.index,
        autopct='%1.1f%%', startangle=140)
plt.title("Work Type Distribution", fontsize=14, weight='bold')
plt.show()

# -------------------------------
# SALARY PROCESSING
# -------------------------------
def extract_avg_salary(s):
    nums = re.findall(r'\d+', str(s))
    if len(nums) >= 2:
        return (int(nums[0]) + int(nums[1])) / 2
    elif len(nums) == 1:
        return int(nums[0])
    return None

df['avg_salary'] = df['salary'].apply(extract_avg_salary)
df_salary = df.dropna(subset=['avg_salary'])

print(f"Rows with salary data: {len(df_salary)}")

# -------------------------------
# SALARY DISTRIBUTION
# -------------------------------
plt.figure()
sns.histplot(df_salary['avg_salary'], bins=20, kde=True)
plt.title("Salary Distribution", fontsize=14, weight='bold')
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# -------------------------------
# TOP CITIES BY AVG SALARY
# -------------------------------
top_salary_city = (
    df_salary.groupby('location')['avg_salary']
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure()
sns.barplot(x=top_salary_city.values, y=top_salary_city.index)
plt.title("Top Cities by Average Salary", fontsize=14, weight='bold')
plt.xlabel("Average Salary")
plt.ylabel("City")
plt.tight_layout()
plt.show()

# -------------------------------
# SAVE FINAL DATA
# -------------------------------
df.to_csv("eda_ready_jobs.csv", index=False)

print("EDA completed successfully ✅")