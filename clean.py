import pandas as pd
import re

df = pd.read_csv("jobs.csv", encoding="utf-8", on_bad_lines="skip")

print(f"Original rows: {len(df)}")

# -------------------------------
# CLEAN SALARY
# -------------------------------
df['salary'] = df['salary'].astype(str)
df['salary'] = df['salary'].str.replace('â‚¹', '₹', regex=False)
df['salary'] = df['salary'].str.replace(",", "")
df['salary'] = df['salary'].str.replace(r"a (month|year|day)", "", regex=True)
df = df[df['salary'].str.contains("₹", na=False)]
# -------------------------------
# WORK TYPE
# -------------------------------
def extract_work_type(location):
    location = str(location).lower()

    if "remote" in location:
        return "Remote"
    elif "hybrid" in location:
        return "Hybrid"
    else:
        return "Onsite"

df['work_type'] = df['location'].apply(extract_work_type)

# -------------------------------
# CLEAN LOCATION
# -------------------------------
def clean_location(loc):
    loc = str(loc)
    loc = re.sub(r"(?i)remote in\s*", "", loc)
    loc = re.sub(r"(?i)hybrid in\s*", "", loc)
    return loc.strip()

df['location'] = df['location'].apply(clean_location)

# -------------------------------
# REMOVE EMPTY
# -------------------------------
df = df[df['title'].notna()]
df = df[df['company'].notna()]


# -------------------------------
# REMOVE DUPLICATES (FIXED)
# -------------------------------
if "job_url" in df.columns:
    df = df.drop_duplicates(subset=["job_url"])
else:
    df = df.drop_duplicates()

# -------------------------------
# SAVE
# -------------------------------
df.to_csv("clean_jobs.csv", index=False, encoding="utf-8-sig")

print(f"Final rows: {len(df)}")