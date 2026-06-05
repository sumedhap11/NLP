# -*- coding: utf-8 -*-
"""
Created on Thu Oct 30 10:42:14 2025

@author: sumed
"""

import pandas as pd
import numpy as np
wbcd=pd.read_csv("c:/4-NLP/wbcd.csv")
#there are 569 rows and 12 columns
wbcd.describe()
#in output column there is only B for Benien and M for Malignant
#let us first convert it as Benign and Malignant
#Benign=A noncancerous,Malignant=A cancerous
wbcd['diagnosis']=np.where(wbcd['diagnosis']=='B','Beniegn',wbcd['diagnosis'])
wbcd
#In wbcd there is column named'diagnosis',where ever ther is 'B' replace benign
wbcd['diagnosis']=np.where(wbcd['diagnosis']=='M','Malignanat',wbcd['diagnosis'])
wbcd
##################
#0 th column is patient ID let us drop it
wbcd=wbcd.iloc[:,1:32]
######3
#Normalization
def norm_func(i):
    x=(i-i.min())/(i.max()-i.min())
    return x

wbcd_n=norm_func(wbcd.iloc[:,1:32])
#######
X=np.array(wbcd_n.iloc[:,1:])
y=np.array(wbcd['diagnosis'])

#############
#now let us split the data into training and testing
from sklearn.model_selection import train_test_split 
x_train,x_test,y_train,y_test=train_test_split(X,y,test_size=0.2)

#here you are passing x,y instead dataframe handle
#there could chances of unbalancing of data
#let us assume you have 100 data points out of which 80NC and 20 Cancer
#these data points must be equaliiy distributed
#there is stratified sampling concept is used
from sklearn.neighbors import KNeighborsClassifier
knn=KNeighborsClassifier(n_neighbors=21)
knn.fit(x_train,y_train)
pred=knn.predict(x_test)
pred

#
from sklearn.metrics import accuracy_score
print(accuracy_score(pred,y_test))
pd.crosstab(pred,y_test)
#
############
acc=[]

for i in range(3,50,2):
    neigh=KNeighborsClassifier(n_neighbors=i)
    neigh.fit(x_train,y_train)
    train_acc=np.mean(neigh.predict(x_train)==y_train)
    test_acc=np.mean(neigh.predict(x_test)==y_test)
    acc.append([train_acc,test_acc])

import matplotlib.pyplot as plt
plt.plot(np.arange(3,50,2),[i[0] for i in acc],"ro-")
plt.plot(np.arange(3,50,2),[i[1] for i in acc],"bo-")

knn=KNeighborsClassifier(n_neighbors=11)
knn.fit(x_train,y_train)
pred=knn.predict(x_test)
accuracy_score(pred,y_test)
pd.crosstab(pred,y_test)
