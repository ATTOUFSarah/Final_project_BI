# Step 1: Import libraries
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.neighbors import KNeighborsClassifier

# Step 2: Load Sales table from Power BI
sales = dataset  # Power BI passes the selected Sales table as 'dataset'

# Step 3: Load category JSON directly
products = pd.read_json(r"C:\Users\PC\Documents\project cv\category.json")  # change path if needed

# Step 4: Merge Sales with products on Product column
merged = pd.merge(
    sales,
    products,
    left_on='Product',   # column in Sales table
    right_on='Product',  # column in JSON table
    how='left'
)

# Step 5: Only keep rows where Category exists for training
train = merged[merged['Category'].notnull()]

# Step 6: Convert Product names to numeric features
vectorizer = CountVectorizer()
X_train = vectorizer.fit_transform(train['Product'])
y_train = train['Category']

# Step 7: Train KNN classifier
knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(X_train, y_train)

# Step 8: Predict missing categories
test = merged[merged['Category'].isnull()]
X_test = vectorizer.transform(test['Product'])
predicted = knn.predict(X_test)

# Step 9: Fill predicted categories back into merged table
merged.loc[merged['Category'].isnull(), 'Category'] = predicted

# Step 10: Return final table to Power BI
result = merged[['Product', 'Category']]
