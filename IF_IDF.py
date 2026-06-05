# -*- coding: utf-8 -*-
"""
Created on Mon Jan 19 10:13:04 2026

@author: sumed
"""

from sklearn.feature_extraction import TfidfVectorizer
corpus=[
        "Thor eating pizza,Loki is eating pizza,Ironman ate pizza alredy",
        "Apple is announing new iphone tomorrow",
        "Tesla is announcing new model-3 tomorrow",
        "Google is announcing new surface tomorrow",
        "Amazon is announcing new surface tomorrow",
        "I am eating biryani and you are eating grapes"]

v=TfidfVectorizer()


all_feature_names=v.get_feature_names_out()
for word in all_feature_names:
    index=v.vocabulary_.get(word)
    idf_score=v.idf_[index]
    print(f"{word}:{idf_score}")
############
import pandas as pd
df=pd.read_csv("c:/4-NLP/Ecommerse_data.csv")   

print(df.shape)
df.head(5)

df['label'].value_counts()
df['label_num']=df['label'].map({
    'Household':0,
    'Book'})


df.head(5)
from sklearn.model_selection import train_test_split
X_train,X_test,y_train,y_test=train_test+split(
    df.Text,
    df.label_num,
    test_size=0.2,
    random_state=2022,
    strtify=df.label_num)
print("Shape of  X_train:",X_train.shape)
print("shape of X_test:",X_test.shape)
y_train.value_counts()
y_test.value_counts()

##########

















