import pandas as pd
import re

# ML
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import LabelEncoder

# -------------------------------
# LOAD DATA
# -------------------------------
df = pd.read_csv("eda_ready_jobs.csv")

# -------------------------------
# CLEAN SALARY → NUMERIC
# -------------------------------
def extract_avg_salary(s):
    nums = re.findall(r'\d+', str(s))
    if len(nums) >= 2:
        return (int(nums[0]) + int(nums[1])) / 2
    elif len(nums) == 1:
        return int(nums[0])
    return None

df['avg_salary'] = df['salary'].apply(extract_avg_salary)

# remove rows without salary
df = df.dropna(subset=['avg_salary'])

# -------------------------------
# SELECT FEATURES
# -------------------------------
df_model = df[['title', 'location', 'work_type', 'avg_salary']].copy()

# -------------------------------
# ENCODE CATEGORICAL DATA
# -------------------------------
le_title = LabelEncoder()
le_location = LabelEncoder()
le_work = LabelEncoder()

df_model['title'] = le_title.fit_transform(df_model['title'])
df_model['location'] = le_location.fit_transform(df_model['location'])
df_model['work_type'] = le_work.fit_transform(df_model['work_type'])

# -------------------------------
# SPLIT DATA
# -------------------------------
X = df_model[['title', 'location', 'work_type']]
y = df_model['avg_salary']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# -------------------------------
# TRAIN MODEL
# -------------------------------
model = LinearRegression()
model.fit(X_train, y_train)

# -------------------------------
# TEST MODEL
# -------------------------------
score = model.score(X_test, y_test)

print(f"Model Accuracy (R² Score): {score:.2f}")

# -------------------------------
# PREDICTION EXAMPLE
# -------------------------------
sample = [[
    le_title.transform([df['title'].iloc[0]])[0],
    le_location.transform([df['location'].iloc[0]])[0],
    le_work.transform([df['work_type'].iloc[0]])[0]
]]

predicted_salary = model.predict(sample)

print(f"Predicted Salary: ₹{int(predicted_salary[0])}")