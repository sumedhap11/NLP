# -*- coding: utf-8 -*-
"""
Created on Tue Nov  4 10:30:18 2025

@author: sumed
"""
import  pandas as pd
df=pd.read_csv("c:/4-NLP/sms_raw_NB.csv",encoding="ISO-8859-1")
print(df.shape)
df.info()
df.head()
'''
Total Rows:5,559
Total cloumns:2
type:class label(ham or spam)

'''