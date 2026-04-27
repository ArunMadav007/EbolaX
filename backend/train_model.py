import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import pickle
import os

# 1. Load the dataset
data_path = os.path.join("..", "data", "combined_dataset.csv")
print(f"Loading dataset from {data_path}...")
df = pd.read_csv(data_path)

# 2. Prepare features and target
X = df[['Temperature', 'Platelets', 'WBC', 'AST', 'Creatinine']]
y = df['Has_Ebola']

# 3. Split data into training (80%) and testing (20%)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Train Model (Decision Tree - Python equivalent of MATLAB's fitctree)
print("Training the AI Decision Tree model...")
model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)

# 5. Evaluate the Model
y_pred = model.predict(X_test)
acc = accuracy_score(y_test, y_pred)
print(f"Model Training Complete.\nAccuracy on Test Set: {acc * 100:.2f}%")

# 6. Save the trained model to disk
model_path = "ebola_model.pkl"
with open(model_path, 'wb') as f:
    pickle.dump(model, f)
print(f"Model saved successfully as {model_path}. The server is ready.")
