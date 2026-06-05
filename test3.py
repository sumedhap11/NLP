# -*- coding: utf-8 -*-
"""
Created on Mon Nov 17 18:15:09 2025

@author: sumed
"""

#Q1
# a. Load the Iris dataset
from sklearn.datasets import load_iris
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# Load dataset
iris = load_iris()

# Convert to DataFrame
df = pd.DataFrame(iris.data, columns=iris.feature_names)
df['target'] = iris.target

# b. Display shape and first five rows
print("Shape of dataset:", df.shape)
print(df.head())

# c. Split the data into train and test sets (test_size = 0.30)
X = df.iloc[:, :-1]
y = df['target']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.30, random_state=42, stratify=y
)

# d. Train KNN classifier with k=3
knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(X_train, y_train)

# e. Predict and calculate accuracy
y_pred = knn.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print("\nAccuracy of KNN model:", accuracy)

# f. Confusion matrix and classification report
print("\nConfusion Matrix:\n", confusion_matrix(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))

Shape: (150, 5)
#############

#Q2
# Q2: Optimal K Analysis

from sklearn.datasets import load_iris
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt

# a. Load Iris dataset
iris = load_iris()
df = pd.DataFrame(iris.data, columns=iris.feature_names)
df['target'] = iris.target

# Features and target
X = df.iloc[:, :-1]
y = df['target']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)

# b. Train KNN with k = 1 to 20
accuracy_list = []

for k in range(1, 20 + 1):
    knn = KNeighborsClassifier(n_neighbors=k)
    knn.fit(X_train, y_train)
    y_pred = knn.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    accuracy_list.append(acc)

# c. Plot k vs accuracy
plt.figure(figsize=(8,5))
plt.plot(range(1,21), accuracy_list, marker='o')
plt.xlabel("K Value")
plt.ylabel("Accuracy")
plt.title("K vs Accuracy (Iris Dataset)")
plt.grid(True)
plt.show()

# d. Best K value
best_k = accuracy_list.index(max(accuracy_list)) + 1
print("Best K value based on highest accuracy:", best_k)
print("Highest accuracy:", max(accuracy_list))

#############
#Q3
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import confusion_matrix
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# Load dataset
iris = load_iris()
X = iris.data
y = iris.target
class_names = iris.target_names

# Train–test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)

# Feature scaling
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Best K value (replace with your result from Q2)
k_best = 5   # Example
model = KNeighborsClassifier(n_neighbors=k_best)

# Train model
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Confusion matrix
cm = confusion_matrix(y_test, y_pred)

# Convert to DataFrame for seaborn
cm_df = pd.DataFrame(cm, index=class_names, columns=class_names)

# Heatmap
plt.figure(figsize=(6,4))
sns.heatmap(cm_df, annot=True, cmap="Blues", fmt="d")
plt.title(f"Confusion Matrix Heatmap (k={k_best})")
plt.ylabel("Actual Class")
plt.xlabel("Predicted Class")
plt.show()

###############
#Q4
import pandas as pd
import string
import nltk
from nltk.corpus import stopwords
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import seaborn as sns
import matplotlib.pyplot as plt

# Download stopwords if not available
nltk.download('stopwords')

# ---------------------------------------------------
# a. Load Dataset
# ---------------------------------------------------
df = pd.read_csv("sms_spam.csv")  # columns: label, message
df.columns = ['label', 'message']

# Map labels to binary (ham=0, spam=1)
df['label'] = df['label'].map({'ham': 0, 'spam': 1})

# ---------------------------------------------------
# b. Preprocess text
# ---------------------------------------------------
stop_words = set(stopwords.words("english"))

def preprocess_text(text):
    text = text.lower()                                      # lowercase
    text = "".join([ch for ch in text if ch not in string.punctuation])  # remove punctuation
    words = text.split()
    words = [w for w in words if w not in stop_words]        # remove stopwords
    return " ".join(words)

df["cleaned"] = df["message"].apply(preprocess_text)

# ---------------------------------------------------
# c. Vectorization (CountVectorizer or TF-IDF)
# ---------------------------------------------------
tfidf = TfidfVectorizer()
X = tfidf.fit_transform(df["cleaned"])

y = df["label"]

# ---------------------------------------------------
# d. Train–test split and MultinomialNB
# ---------------------------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

model = MultinomialNB()
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# ---------------------------------------------------
# e. Evaluation
# ---------------------------------------------------
accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy)

# Confusion matrix
cm = confusion_matrix(y_test, y_pred)
print("\nConfusion Matrix:\n", cm)

# Classification report
print("\nClassification Report:\n")
print(classification_report(y_test, y_pred))

# Heatmap for confusion matrix
plt.figure(figsize=(6,4))
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues",
            xticklabels=["Ham", "Spam"],
            yticklabels=["Ham", "Spam"])
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Confusion Matrix Heatmap")
plt.show()

###########
#Q5
import nltk
from nltk.corpus import movie_reviews
import random
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer, CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import seaborn as sns
import matplotlib.pyplot as plt

# Download dataset if needed
nltk.download('movie_reviews')

# ----------------------------------------------------------
# a. Load movie reviews from nltk.corpus.movie_reviews
# ----------------------------------------------------------
documents = []
for category in movie_reviews.categories():
    for fileid in movie_reviews.fileids(category):
        documents.append((movie_reviews.raw(fileid), category))

# Shuffle to mix positive and negative reviews
random.shuffle(documents)

# Convert to DataFrame
df = pd.DataFrame(documents, columns=['review', 'label'])

# Map labels to binary (pos=1, neg=0)
df['label'] = df['label'].map({'neg': 0, 'pos': 1})

# ----------------------------------------------------------
# b. Prepare labeled dataset (already done above)
# ----------------------------------------------------------
X = df['review']
y = df['label']

# ----------------------------------------------------------
# c. Vectorization (TF-IDF or CountVectorizer)
# ----------------------------------------------------------
vectorizer = TfidfVectorizer(stop_words='english', max_features=5000)
X_vect = vectorizer.fit_transform(X)

# ----------------------------------------------------------
# d. Train–test split + MultinomialNB training
# ----------------------------------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X_vect, y, test_size=0.25, random_state=42, stratify=y)

model = MultinomialNB()
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# ----------------------------------------------------------
# Evaluation
# ----------------------------------------------------------
accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy)

print("\nClassification Report:\n")
print(classification_report(y_test, y_pred, target_names=["Negative", "Positive"]))

cm = confusion_matrix(y_test, y_pred)

# Heatmap
plt.figure(figsize=(6,4))
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues",
            xticklabels=["Neg", "Pos"], yticklabels=["Neg", "Pos"])
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Confusion Matrix - Movie Reviews")
plt.show()
##########