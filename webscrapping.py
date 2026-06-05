# -*- coding: utf-8 -*-
"""
Created on Tue Jan 20 09:39:25 2026

@author: sumed
"""

from bs4 import BeautifulSoup as bs
import requests
import pandas as pd

#step1:choose a demo website
link="https://quotes.toscrape.com/"
#step2:send request to website
page=requests.get(link)
print("Status Code:",page.status_code)
#step3:parse HTML content
soup=bs(page.content,'html.parser')
#step4:Extract data 
quotes=soup.find_all('span',class_='text')
authors=soup.find_all('small',class_='author')

#step5:clean and store in lists
quote_list=[q.get_text() for q in quotes]
author_list=[a.get_text() for a in authors]

#step6:display data
for i in range(len(quote_list)):
    print(f"{i+1}.{quote_list[i]}-{author_list[i]}")

#step7:save to csv
df=pd.DataFrame({'Quote':quote_list,'Author':author_list})
df.to_csv('quotes_scraped.csv',index=False)
print("\nData saved to quotes_scraped.csv")


