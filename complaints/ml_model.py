import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
from scipy.sparse import csr_matrix, hstack
import joblib

# -----------------------------
# 1. Load data
# -----------------------------
data = pd.read_csv("complaints.csv", encoding='utf-8')

# -----------------------------
# 2. Encode labels
# -----------------------------
label_encoders = {}
for col in ['department', 'status', 'urgency']:
    le = LabelEncoder()
    data[col] = le.fit_transform(data[col])
    label_encoders[col] = le

# -----------------------------
# 3. Text and location preprocessing
# -----------------------------
vectorizer = TfidfVectorizer(stop_words='english', max_features=500)
X_desc = vectorizer.fit_transform(data['description'])

X_loc = pd.get_dummies(data['location'])
X_loc_sparse = csr_matrix(X_loc.values.astype(float))

# Combine text + location
X_final = hstack([X_desc, X_loc_sparse])

# -----------------------------
# 4. Prepare target variables
# -----------------------------
y_department = data['department']
y_status = data['status']
y_urgency = data['urgency']

# -----------------------------
# 5. Split data into training/testing (80/20)
# -----------------------------
X_train, X_test, y_dep_train, y_dep_test = train_test_split(X_final, y_department, test_size=0.2, random_state=42)
_, _, y_status_train, y_status_test = train_test_split(X_final, y_status, test_size=0.2, random_state=42)
_, _, y_urg_train, y_urg_test = train_test_split(X_final, y_urgency, test_size=0.2, random_state=42)

# -----------------------------
# 6. Train Random Forest models
# -----------------------------
def train_and_evaluate(X_train, X_test, y_train, y_test, target_name):
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    print(f"--- Classification Report for {target_name} ---")
    print(classification_report(y_test, y_pred))
    return model

model_department = train_and_evaluate(X_train, X_test, y_dep_train, y_dep_test, "Department")
model_status = train_and_evaluate(X_train, X_test, y_status_train, y_status_test, "Status")
model_urgency = train_and_evaluate(X_train, X_test, y_urg_train, y_urg_test, "Urgency")

# -----------------------------
# 7. Save models and preprocessing objects
# -----------------------------
joblib.dump(model_department, 'department_model.pkl')
joblib.dump(model_status, 'status_model.pkl')
joblib.dump(model_urgency, 'urgency_model.pkl')
joblib.dump(vectorizer, 'tfidf_vectorizer.pkl')
joblib.dump(X_loc.columns, 'location_columns.pkl')
joblib.dump(label_encoders, 'label_encoders.pkl')

print("Models and preprocessing objects saved successfully!")
