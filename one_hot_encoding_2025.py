# -*- coding: utf-8 -*-
"""
Created on Fri Jan 16 10:01:58 2026

@author: sumed
"""
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer

df=pd.read_csv("c:/4-NLP/homeprices.csv")
print("Original Data:")
print(df)

X=df[['town','area']]
y=df['price']
'''
|town        |area|
|west windsor|2600|
|robbinville |2800|
|east winsor |3000|
If you have a column like town with 3 categories:
'''

encoder=ColumnTransformer(
    [('town_encoder',OneHotEncoder(drop='first'),[0])],
    remainder='passthrough')

X_encoded=encoder.fit_transform(X)
model=LinearRegression()
model.fit(X_encoded,y)

print("West Windsor (3400 sq.ft):",model.predict([[0,0,3400]]))
print("Robbinville (2800 sq.ft):",model.predict([[1,0,2800]]))
print("East Windsor (3000 sq.ft):",model.predict([[0,1,3000]]))
print("Model Accuracy (R_Square score):",model.score(X_encoded,y))


      