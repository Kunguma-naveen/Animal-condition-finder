import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix
import matplotlib.pyplot as plt
import joblib
import numpy as np
df = pd.read_csv("data.csv")
df = df.dropna(subset=["Dangerous"])
label_encoders = {}
for col in ["AnimalName", "symptoms1", "symptoms2", "symptoms3", "symptoms4", "symptoms5", "Dangerous"]:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    label_encoders[col] = le

X = df[["AnimalName", "symptoms1", "symptoms2", "symptoms3", "symptoms4", "symptoms5"]]
y = df["Dangerous"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

acc = accuracy_score(y_test, y_pred)
print("Model Accuracy:", acc)
print("\nClassification Report:\n", classification_report(y_test, y_pred))
cm = confusion_matrix(y_test, y_pred)
fig, data = plt.subplots(figsize=(6,5))
im = data.imshow(cm, cmap="Blues")
for i in range(cm.shape[0]):
    for j in range(cm.shape[1]):
        data.text(j, i, cm[i, j], ha="center", va="center", color="black")

data.set_xticks(np.arange(len(label_encoders["Dangerous"].classes_)))
data.set_yticks(np.arange(len(label_encoders["Dangerous"].classes_)))
data.set_xticklabels(label_encoders["Dangerous"].classes_)
data.set_yticklabels(label_encoders["Dangerous"].classes_)
data.set_xlabel("Predicted")
data.set_ylabel("Actual")
data.set_title("Confusion Matrix")
plt.colorbar(im)
plt.show()
importances = model.feature_importances_
plt.figure(figsize=(7,5))
plt.barh(X.columns, importances, color="skyblue")
plt.xlabel("Importance")
plt.title("Feature Importance")
plt.show()
joblib.dump(model, "animal_model.pkl")
joblib.dump(label_encoders, "label_encoders.pkl")

print("\n Model and encoders saved successfully!")
