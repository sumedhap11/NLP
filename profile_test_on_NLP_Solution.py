# -*- coding: utf-8 -*-
"""
Created on Mon Nov  3 05:53:01 2025

@author: user
"""

import re

# ---------- Input Text ----------
text = """Department of Computer Science (6 professors):
Dr. A. K. Sharma, Ph.D. (IITB), M.Tech; Experience: 12 years
Prof. Neha Gupta — M.E., PhD; 8 yrs
Dr. Ritu Verma, Ph.D.; 10 years of experience
Prof. S. R. Kulkarni, M.Tech - 15 years
Dr. Pooja Singh, PhD (IISc); Exp: 6 yrs
Prof. Mohit Rao; M.Sc., Ph.D. - 9 years

Department of Electronics & Communication (4 professors):
Prof. Anil Bhatia, Ph.D. (IITD) - 14 yrs
Dr. Kavya Menon, M.Tech; Experience: 7 years
Prof. Ramesh Iyer — Ph.D.; 11 years
Dr. Latha Nair, PhD; Exp 5 yrs
"""

# ---------- Step 1: Find Departments ----------
dept_pattern = r"Department of (.+?) \((\d+) professors\):"
departments = re.findall(dept_pattern, text)

# ---------- Step 2: Split by Department ----------
dept_blocks = re.split(dept_pattern, text)[1:]  # split text keeping data parts

# ---------- Step 3: Process Each Department ----------
for i in range(0, len(dept_blocks), 3):
    dept_name = dept_blocks[i].strip()
    prof_count = dept_blocks[i + 1].strip()
    dept_text = dept_blocks[i + 2].strip()

    print(f"\n Department: {dept_name}  ({prof_count} Professors)")
    print("-" * 60)

    # ---------- Step 4: Extract Professor Info ----------
    # Pattern: Name before comma or dash, qualification(s) in middle, experience number at end
    prof_pattern = r"([A-Za-z.\s]+),?([^0-9]*)?(\d+)\s*(?:yrs|years)"
    professors = re.findall(prof_pattern, dept_text)

    for name, qualification, experience in professors:
        print(f" Name: {name.strip()}")
        print(f" Qualification: {qualification.strip(' ,;–—')}")
        print(f" Experience: {experience} years\n")
####################################################
#Q.2  
# Q2: tokenization and n-grams (simple split, punctuation removed)
import re
from pprint import pprint

import re
def n_gram_extractor(input_str, n):
    tokens = re.sub(r'([^\s\w]|_)+', ' ', input_str).split()
    for i in range(len(tokens)-n+1):
        print(tokens[i:i+n])


text = """Artificial Intelligence is transforming education by personalizing learning experiences for students.
Intelligent tutoring systems can adapt to each learner’s pace and style, while AI-powered analytics help teachers identify students who need additional support.
In the future, AI will make education more inclusive, efficient, and engaging."""



n_gram_extractor(text, 2)

n_gram_extractor(text, 3)


###another way

text = """Artificial Intelligence is transforming education by personalizing learning experiences for students.
Intelligent tutoring systems can adapt to each learner’s pace and style, while AI-powered analytics help teachers identify students who need additional support.
In the future, AI will make education more inclusive, efficient, and engaging."""

# lowercase & remove punctuation (keep apostrophes normalized)
clean = re.sub(r'[^\w\s]', '', text.lower())
tokens = clean.split()

# unigrams, bigrams, trigrams
unigrams = tokens
bigrams = list(zip(tokens, tokens[1:]))
trigrams = list(zip(tokens, tokens[1:], tokens[2:]))

print("Unigrams (first 20):", unigrams[:20])
print("Bigrams (first 20):", bigrams[:20])
print("Trigrams (first 20):", trigrams[:20])
###################################
#Q.3
# Q3: stemming vs lemmatization using NLTK
# If running first time, you may need: nltk.download('punkt'); nltk.download('wordnet'); nltk.download('omw-1.4')
import re
from nltk.stem import PorterStemmer, WordNetLemmatizer
from nltk.tokenize import word_tokenize

text = """The students were studying different technologies that are transforming the education system.
They discovered that digital learning platforms make it easier for teachers to analyze students’ performance and provide personalized guidance.
As education evolves, learning methods are becoming more interactive and engaging."""

# preprocess
clean = re.sub(r'[^\w\s]', '', text.lower())
tokens = word_tokenize(clean)

stemmer = PorterStemmer()
lemmatizer = WordNetLemmatizer()

stems = [stemmer.stem(t) for t in tokens]
lemmas = [lemmatizer.lemmatize(t) for t in tokens]

print("Original tokens:", tokens[:20])
print("Stems:", stems[:20])
print("Lemmas:", lemmas[:20])

# Short answers:
print("\nWhen prefer stemming? -> Fast IR tasks, search, approximate matching.")
print("When prefer lemmatization? -> When you need dictionary-valid roots and better NLP understanding.")
############################
# Q4: one-hot (CountVectorizer), TF-IDF, and Word2Vec (gensim)
import pandas as pd
import re
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from gensim.models import Word2Vec
from nltk.tokenize import word_tokenize
import pandas as pd

corpus = [
 "Artificial Intelligence is reshaping industries across the world.",
 "Machine learning models help organizations make better decisions using data.",
 "Deep learning allows systems to recognize images, understand language, and even drive cars autonomously.",
 "AI is becoming an essential part of modern technology."
]

# preprocess (lowercase, remove punctuation)
clean = [re.sub(r'[^\w\s]', '', s.lower()) for s in corpus]

# One-hot (binary)
cv = CountVectorizer(binary=True)
one_hot = cv.fit_transform(clean).toarray()
print("Vocabulary:", cv.get_feature_names_out())
print("One-hot matrix:\n", pd.DataFrame(one_hot, columns=cv.get_feature_names_out()))

# TF-IDF
tv = TfidfVectorizer()
tfidf = tv.fit_transform(clean).toarray()
print("\nTF-IDF matrix:\n", pd.DataFrame(tfidf, columns=tv.get_feature_names_out()))

# Word2Vec (train on tokenized sentences)
tokenized = [word_tokenize(s) for s in clean]
w2v = Word2Vec(sentences=tokenized, vector_size=50, window=3, min_count=1, workers=1, seed=42)
print("\nVector for 'learning' (sample):", w2v.wv['learning'][:6], "...")
print("Most similar to 'learning':", w2v.wv.most_similar('learning', topn=5))
############################
# Q5: parse local courses.html and make a DataFrame (BeautifulSoup)
from bs4 import BeautifulSoup
import pandas as pd

# read local file
with open("courses.html", "r", encoding="utf-8") as f:
    html = f.read()

soup = BeautifulSoup(html, "html.parser")
courses = soup.find_all("div", class_="course")

rows = []
for c in courses:
    name = c.find("h2").get_text(strip=True)
    ps = c.find_all("p")
    # remove labels like 'Duration:'
    duration = ps[0].get_text(strip=True).replace("Duration:", "").strip()
    fees = ps[1].get_text(strip=True).replace("Fees:", "").strip()
    trainer = ps[2].get_text(strip=True).replace("Trainer:", "").strip()
    rows.append([name, duration, fees, trainer])

df = pd.DataFrame(rows, columns=["Course Name", "Duration", "Fees", "Trainer"])
print(df)
# optional: df.to_csv("courses.csv", index=False)

