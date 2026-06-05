# -*- coding: utf-8 -*-
"""
Created on Mon Nov 10 09:16:51 2025

@author: sumed
"""
#Q1
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score,confusion_matrix,classification_report

iris=load_iris()

df=pd.DataFrame(data=iris.data,columns=iris.feature_names)
df['target']=iris.target

print("shape of dataset:",df.shape)
print("\nFirst five rows of the dataset:")
print(df.head())

X = iris.data
y = iris.target
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size = 0.3, random_state = 42)

# d. Train a KNN classifier with k=3
knn = KNeighborsClassifier(n_neighbors = 3)
knn.fit(X_train, y_train)

# e. Predict and calculate the accuracy score on the test data
y_pred = knn.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print("\nAccuracy of KNN (k=3):", accuracy)

# f. Display the confusion matrix and classification report
cm = confusion_matrix(y_test, y_pred)
print("\nConfusion Matrix:")
print(cm)

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

#############
#Q2
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt

iris = load_iris()
X = iris.data
y = iris.target

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size = 0.3, random_state = 42)

# b. Train KNN models with k ranging from 1 to 20
accuracy_scores = []

for k in range(1, 21):
    knn = KNeighborsClassifier(n_neighbors = k)
    knn.fit(X_train, y_train)
    y_pred = knn.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    accuracy_scores.append(acc)

# c. Plot a line chart of k vs accuracy
plt.figure(figsize=(8,5))
plt.plot(range(1, 21), accuracy_scores, marker='o', linestyle='-', color='b')
plt.title("K Value vs Accuracy (Iris Dataset)")
plt.xlabel("Number of Neighbors (k)")
plt.ylabel("Accuracy")
plt.grid(True)
plt.show()

# d. Identify the best k value based on test accuracy
best_k = accuracy_scores.index(max(accuracy_scores)) + 1
print(f"\nBest k value: {best_k}")
print(f"Highest Accuracy: {max(accuracy_scores):.4f}")

##################
#Q3
# a. Use the same Iris dataset and best k value found in Q2
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import confusion_matrix
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# Load dataset
iris = load_iris()
X = iris.data
y = iris.target

# Split the dataset (same as before)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Best k value from Q2 (usually k = 3)
best_k = 3

# Train KNN classifier with the best k
knn = KNeighborsClassifier(n_neighbors=best_k)
knn.fit(X_train, y_train)

# b. Predict labels on the test set
y_pred = knn.predict(X_test)

# c. Generate a confusion matrix and display it as a heatmap using Seaborn
cm = confusion_matrix(y_test, y_pred)

plt.figure(figsize=(6,4))
sns.heatmap(cm, annot=True, cmap='Blues', fmt='d',
            xticklabels=iris.target_names,
            yticklabels=iris.target_names)
plt.title(f"KNN Confusion Matrix Heatmap (k={best_k})")
plt.xlabel("Predicted Labels")
plt.ylabel("True Labels")
plt.show()

# d. Interpretation
print("\nInterpretation:")
print("The heatmap shows how many instances of each Iris class were correctly or incorrectly classified.")
print("Diagonal cells represent correct predictions, while off-diagonal cells show misclassifications.")

# Check if any misclassifications exist
if np.array_equal(y_test, y_pred):
    print("✅ All classes were classified correctly. No misclassification occurred.")
else:
    # Find which class was most misclassified
    misclass_counts = cm.sum(axis=1) - np.diag(cm)
    misclassified_class = iris.target_names[np.argmax(misclass_counts)]
    print(f"⚠️ The most frequently misclassified class is: {misclassified_class}")


############
#Q4
# a. Load the SMS Spam dataset
import pandas as pd

# Load dataset (assuming sms_spam.csv is available locally)
df = pd.read_csv('sms_spam.csv', encoding='latin-1')  # encoding may vary
df = df[['v1', 'v2']]  # Keep only label and message columns
df.columns = ['label', 'message']

# Display first few rows
print("First 5 rows of dataset:")
print(df.head())

# b. Preprocess text: lowercase, remove stopwords, and punctuation
import string
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from nltk.corpus import stopwords
import nltk

# Download stopwords if not already
nltk.download('stopwords')
stop_words = set(stopwords.words('english'))

# Text preprocessing function
def preprocess_text(text):
    text = text.lower()  # lowercase
    text = ''.join([char for char in text if char not in string.punctuation])  # remove punctuation
    text = ' '.join([word for word in text.split() if word not in stop_words])  # remove stopwords
    return text

# Apply preprocessing
df['clean_message'] = df['message'].apply(preprocess_text)

# c. Vectorize the SMS messages
vectorizer = TfidfVectorizer()  # Can also use CountVectorizer()
X = vectorizer.fit_transform(df['clean_message'])
y = df['label'].map({'ham':0, 'spam':1})  # Encode labels

# d. Split into train/test and apply MultinomialNB
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
nb_model = MultinomialNB()
nb_model.fit(X_train, y_train)
y_pred = nb_model.predict(X_test)

# e. Evaluate using accuracy, confusion matrix, and classification report
accuracy = accuracy_score(y_test, y_pred)
cm = confusion_matrix(y_test, y_pred)
report = classification_report(y_test, y_pred, target_names=['Ham','Spam'])

print(f"\nAccuracy: {accuracy:.4f}")
print("\nConfusion Matrix:")
print(cm)
print("\nClassification Report:")
print(report)


###########
#Q5
# a. Load movie reviews from nltk.corpus.movie_reviews
import nltk
from nltk.corpus import movie_reviews
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# Download required NLTK datasets
nltk.download('movie_reviews')

# b. Prepare a labeled dataset for positive/negative classification
documents = []
labels = []

for fileid in movie_reviews.fileids():
    text = movie_reviews.raw(fileid)
    label = movie_reviews.categories(fileid)[0]  # 'pos' or 'neg'
    documents.append(text)
    labels.append(label)

df = pd.DataFrame({'review': documents, 'label': labels})
print("First 5 rows of movie review dataset:")
print(df.head())

# c. Vectorize the text
vectorizer = TfidfVectorizer(stop_words='english')  # Or CountVectorizer()
X = vectorizer.fit_transform(df['review'])
y = df['label'].map({'neg':0, 'pos':1})  # Encode labels as 0/1

# Split into training and test sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# d. Train a MultinomialNB model and evaluate its accuracy
nb_model = MultinomialNB()
nb_model.fit(X_train, y_train)
y_pred = nb_model.predict(X_test)

# Evaluate model
accuracy = accuracy_score(y_test, y_pred)
cm = confusion_matrix(y_test, y_pred)
report = classification_report(y_test, y_pred, target_names=['Negative','Positive'])

print(f"\nAccuracy: {accuracy:.4f}")
print("\nConfusion Matrix:")
print(cm)
print("\nClassification Report:")
print(report)








