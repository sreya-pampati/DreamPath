import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score
from sklearn.impute import SimpleImputer
from collections import Counter

# Load dataset
df = pd.read_csv('guidance_app/data/dataset9000.csv')

# Map non-numeric ratings to numeric values
rating_map = {
    'Not Interested': 0,
    'Poor': 1,
    'Beginner': 2,
    'Average': 3,
    'Intermediate': 4,
    'Professional': 5,
    'Excellent': 6
}

# Apply mapping to the dataset
for column in df.columns[:-1]:  
    df[column] = df[column].map(rating_map)

# Handle missing values in the feature columns by imputing with the mean
imputer = SimpleImputer(strategy='mean')
X = df.drop('Role', axis=1)
X_imputed = pd.DataFrame(imputer.fit_transform(X), columns=X.columns)

# Extract the target column separately
y = df['Role']

# Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X_imputed, y, test_size=0.2, random_state=42)

# Scale the features
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Train the KNN model
knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(X_train_scaled, y_train)

# Function to get the top 3 predictions
def get_top_3_predictions(model, X):
    # Get the indices of the neighbors
    neighbors = model.kneighbors(X, return_distance=False)
    top_3_predictions = []
    for i in range(neighbors.shape[0]):
        neighbor_roles = y_train.iloc[neighbors[i]]  # Get the roles of the neighbors
        top_3 = Counter(neighbor_roles).most_common(3)  # Get the 3 most common roles
        top_3_roles = [role for role, _ in top_3]
        top_3_predictions.append(top_3_roles)
    return top_3_predictions

# Get top 3 predictions for the test set
top_3_pred = get_top_3_predictions(knn, X_test_scaled)

# Calculate the accuracy-like metric
correct_predictions = sum([y_test.iloc[i] in top_3_pred[i] for i in range(len(y_test))])
accuracy = correct_predictions / len(y_test) * 100

print(f'Model Accuracy (Top 3 prediction): {accuracy:.2f}%')

# Save the model and scaler to files
with open('guidance_app/data/model.pkl', 'wb') as model_file:
    pickle.dump(knn, model_file)

with open('guidance_app/data/scaler.pkl', 'wb') as scaler_file:
    pickle.dump(scaler, scaler_file)

print('Model and scaler saved to guidance_app/data/')
