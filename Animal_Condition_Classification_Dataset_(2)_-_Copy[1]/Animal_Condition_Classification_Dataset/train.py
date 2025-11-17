import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
import joblib

df = pd.read_csv("data.csv")   



df = df.dropna(subset=["Dangerous"])


label_encoders = {}
for col in ["AnimalName", "symptoms1", "symptoms2", "symptoms3", "symptoms4", "symptoms5", "Dangerous"]:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col].astype(str).str.lower().str.strip())
    label_encoders[col] = le


X = df[["AnimalName", "symptoms1", "symptoms2", "symptoms3", "symptoms4", "symptoms5"]]
y = df["Dangerous"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)


model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)


joblib.dump(model, "animal_model.pkl")
joblib.dump(label_encoders, "label_encoders.pkl")

print(" Model trained and saved as animal_model.pkl")
