# -*- coding: utf-8 -*-
"""
Created on Mon Oct 27 11:29:23 2025

@author: sumed
"""
import pandas as pd
songs2=pd.Series([145,142,38,13],name='counts')
songs2.index

songs3=pd.Series([145,142,38,13],name='counts',index=['paul','John','George','Ringo'])
songs3.index
songs3

import pandas as pd
f1=pd.read_csv('age.csv')
f1=pd.read_csv('c:/2-Python_DS/age.csv')
f1

df=pd.read_excel('c:/2-Python_DS/Bahaman.xlsx')
#None,NaN,nan,and null are synonyms
#The series object behaves similarly to  a NumPy array
import numpy as np
numpy_ser=np.array([145,142,38,13])
songs3[1]
#142
numpy_ser[1]
#They both have methods in commn
songs3.mean()
numpy_ser.mean()

#############################
#the pandas series data structure provide
#support for the basic crud

#prperties create,read,update, and delete.

george=pd.Series([10,7,1,22],
index=['1968','1969','1970','1970'],
name='George_songs')
george

#the previous example illustrates an interesting feature of pandas-the
#index values are strings and they are

george['1968']
george['1970']
for item in george:
    print(item)

############
#updating
#updating values in a series can be a
#little tricky as well
#to update a value
george['1969']=68
george['1969']
george

#Deletion
s=pd.Series([2,3,4],index=[1,2,3])
del s[1]
s
############
#convert types
#string use.astype(str)
#numeric use pd.to
import pandas as pd
songs_66=pd.Series([4,None,11,9],
index=['George','Ringo','John','Paul'],
name='Counts')
songs_66.dtypes

#dtype(float64)
#you can use nullable integer dtupes:
songs_66=pd.Series([3,None,11,9],
                   index=['George','Ringo','John','Paul'],
                   name='Counts',
                   dtype="Int64")

print(songs_66)
print(songs_66.dtypes)

pd.to_numeric(songs_66.apply(str))
#only numeric values can be converted there is NOne
#error
#has options for error handling

pd.to_numeric(songs_66.astype(str),errors='coerce')
#if we pass errors='coerce'
#we can see  that  it supports namy formats
songs_66.dtypes

#dealing eith none
songs_66=pd.Series([3,None,11,9],
                   index=['George','Ringo','John','Paul'],
                   name='Counts')
print(songs_66.dtypes)
songs_66=songs_66.fillna(-1)
songs_66
songs_66=pd.to_numeric(songs_66.apply(str))
print(songs_66.dtypes)

songs_66=songs_66.fillna(-1)
songs_66=songs_66.apply(str)
print(songs_66.dtypes)

songs_66=songs_66.fillna(-1).astype(str)
songs_66.dtypes #object->meaning string values
songs_66.dtypes

songs_66=pd.Series([3,None,11,9],
                   index=['George','Ringo','John','paul'],name='Counts')
songs_66=songs_66.dropna()
songs_66

##############
#append,combining and joining two series
songs_69=pd.Series([7,16,21,39],
                   index=['Ram','Sham','Ghansham','Krishna'],
                   name='Counts')
songs=pd.concat([songs_66,songs_69])
songs

#############
#plotting series
import matplotlib.pyplot as plt
fig=plt.figure()
songs_69.plot()
plt.legend()

################
fig=plt.figure()
songs_69.plot(kind='bar')
songs_66.plot(kind='bar',color='r')
plt.legend()
#############
import numpy as np
data=pd.Series(np.random.randn(500),name='500_random')
fig=plt.figure()
ax=fig.add_subplot(111)
data.hist()
##################























