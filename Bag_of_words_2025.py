# -*- coding: utf-8 -*-
"""
Created on Mon Jan 19 09:28:16 2026

@author: sumed
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import classification_report
from sklearn.pipeline import Pipeline

df=pd.read_csv("C:/4-NLP/spam.csv",encoding='Latin-1')
df=df[['Category','Message']]
df['spam']=df['Category'].apply(lambda x:1 if x=='spam' else 0)
X_train,X_test,y_train,y_test=train_test_split(
    df['Message'],
    df['spam'],
    test_size=0.2,
    random_state=42)

vectorizer=CountVectorizer()
X_train_cv=vectorizer.fit_transform(X_train)
X_test_cv=vectorizer.transform(X_test)

'''
fit_transform()
Purpose:Fits the transformer on data and then transforms it.
Usage:Used on the training dataset.
What happens:
Fit:learns statistics from the data (e.g,mean,std,in/max,vocabulary).

Transform:Applies the transformation using the learned parameters
'''
model=MultinomialNB()
model.fit(X_train_cv,y_train)
y_pred=model.predict(X_test_cv)
print("Classification Report:")
print(classification_report(y_test,y_pred))

new_messages=[
    '''Congratulations! You've won a free ticket to Bahamas.
    Reply WIN to claim.
    ''',"Hey,are we still meeting for Lunch today?"]

new_messages_cv=vectorizer.transform(new_messages)
predictions=model.predict(new_messages_cv)

print("\nNew Message Predictions:")
for msg, pred in zip(new_messages,predictions):
    label="spam"if pred==1 else "Ham"
    print(f"'{msg}':{label}")

pipeline=Pipeline([
    ('vectorizer',CountVectorizer())
    ('classifier',MultinomialNB())])

pipeline.fit(X_train,y_train)
y_pred_pipeline=pipeline.predict(X_test)
print("\nClassification")










