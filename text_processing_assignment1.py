# -*- coding: utf-8 -*-
"""
Created on Mon Nov 10 11:22:17 2025

@author: sumed
"""
import re
print(re.findall(r'a.c',"abc acc a#c a\nc"))

print(re.findall(r'/d',"a1 b2 c3 d# "))
print(re.findall(r'\d\d\d\d\d\d\d\d\d\d',"My mobile number is 9921967666"))

print(re.findall(r'\d{10}',"My mobile number is 9921967666 d#"))
print(re.findall(r'\D',"a1b2"))
print(re.findall(r'\w',"a1_!#"))

print(re.findall(r'\s',"ab\tc\nd"))
print(re.findall(r'\s',"a b\tc\nd"))
###############
#Anchors
import re
print(re.findall(r'^Hello',"Hello worls!Hello again!"))
print(re.findall(r'again!$','Hello World! Hello again!'))
#$-end of string anchor
print(re.findall(r'\bdog\b','hotdog is not the same as dog.'))
#\b-word Boundry
#\B=not a word Boundry
print(re.findall(r'\Bdog\B','hotdog is not the same as dog.'))
"hotdog"
"dog" is at the end of the word-> right side
is a word boundry-> doesnt match \Bdog\B

"dog"(standalone)
"dog" is surrounded by word bounfies doesnt match \Bdog\B
"godog"
"dog" is at end again-> again right side id a word boundry->
doesnt match
now let us try
print(re.findall(r'\Bdog\B','xxdogxx godog hotdog'))
#########
import re

print(re.findall(r'ab*c','ac abc abbc abbbc'))
#b* means: match zero or more bs between a and c
print(re.findall(r'ab+c','ac abc abbc abbbc'))
#b+ means: match at last one b between a and c
print(re.findall(r'colou?r','color colour colouur'))
#u? means: the "u" is optional so both "colour" and "colour" match
print(re.findall(r'a{3}','aa aaa aaaa'))

print(re.findall(r'a{2,}','a aa aaa aaaa'))

print(re.findall(r'a{2,3}','a aa aaa aaaa'))

import re
print(re.findall(r'[aeiou]','data science'))
print(re.findall(r'[a-c]','abcxyz'))
print(re.findall(r'[^aeiou]','data'))
print(re.findall(r'(ab)+','ababab ab abcd'))

['ab','ab','ab']

print(re.findall(r'(?:ab)+','ababab ab abcd'))

#(?:ab)

############
from PyPDF2 import PdfFileReader
from PyPDF2 import PdfReader

reader=PdfReader('c:/4-NLP/python_tutorial.pdf')

print(len(reader.pages))
page=reader.pages[10]
text=page.extract_text()
print(text)
######3
import re
chat1='Hi: Hello, I am having an issue with my order # 412889912'
pattern='order[^\d]*(\d*)'
matches=re.findall(pattern,chat1)
matches

chat2='Hi: I have a problem with my order number 412889912'
pattern='order[^\d]*(\d*)'
matches=re.findall(pattern,chat2)
matches
chat3='Hi: My order 412889912 is having an issue,I was charged 300$ when online it says 280$'
pattern='order[^\d]*(\d*)'
matches=re.findall(pattern,chat3)
matches

###############
def get_pattern_match(pattern,text):
    matches=re.findall(pattern,text)
    if matches:
        return matches[0]
    
get_pattern_match('order[^\d]*(\d*)',cha1)
import re
chat1 = 'Hi: you ask lot of questions   1235678912, abc@xyz.com'
chat2 = 'Hi: here it is: (123)-567-8912, abc@xyz.com'
chat3 = 'Hi: yes, phone: 1235678912 email: abc@xyz.com'

get_pattern_match('[a-zA-Z0-9_]*@\.[a-zA-Z0-9]*',chat1)
get_pattern_match('[a-zA-Z0-9_]@[a-z]*\.[a-zA-Z0-9]*',chat2)
get_pattern_match('[a-zA-Z0-9_]*@[a-z]*\.[a-zA-Z0-9]*',chat3)


######
get_pattern_match('(\d{10})|(\d{3}\)-\d{3}-\d{4})',chat1)
get_pattern_match('(\d{10})|(\d{3}\)-\d{3}-\d{4})',chat2)
get_pattern_match('(\d{10})|(\d{3}\)-\d{3}-\d{4})',chat3)

############
text='''
Born	Elon Reeve Musk
June 28, 1971 (age 53)
Pretoria, South Africa
Citizenship	
South Africa
Canada
United States (from 2002)
Political party	Independent
Spouses	
Justine Wilson
​
​(m. 2000; div. 2008)​
Talulah Riley
​
​(m. 2010; div. 2012)​
​
​(m. 2013; div. 2016)​
Domestic partner	Grimes (2018–2021)
Children	at least 14, including Vivian Wilson[1]
Parents	
Errol Musk (father)
Maye Musk (mother)
Relatives	Musk family
Education	University of Pennsylvania (BA, BS)
Occupation	
Co-Founder and CEO of xAI
CEO and product architect of Tesla
Founder, CEO, and chief engineer of SpaceX
Founder of the Boring Company, X Corp., and
Co-founder of Neuralink, OpenAI, Zip2, and X.com (part of PayPal)
President of the Musk Foundation
De facto leader of the Department of Government 
Efficiency'''

get_pattern_match(r'age (\d+)', text)

get_pattern_match(r'Born(.*)\n',text).strip()
get_pattern_match(r'Born.*\n(.*)\(age',text).strip()

get_pattern_match(r'age (\d+)', text)
#IMP
get_pattern_match(r'\(age.*\n(.*)',text)

###########
def extract_personal_information(text):
    age=get_pattern_match('age (\d+)',text)
    full_name=get_pattern_match('Born(.*)\n',text)
    birth_date=get_pattern_match('Born.*\n(.*)\(age',text).strip()
    birth_place=get_pattern_match('\(age.*\n(.*)',text)
    return{
        'age':int(age),
        'name':full_name.strip(),
        'birth_date':birth_date.strip(),
        'birth_place':birth_place.strip()
    }
extract_personal_information(text)
###################

































