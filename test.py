# -*- coding: utf-8 -*-
"""
Created on Mon Nov  3 09:15:10 2025

@author: sumed
"""
#Q1regular expression
import re
import pandas as pd

# Input text
text = """
Department of Computer Science (6 professors):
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

Department of Mechanical Engineering (3 professors):
Dr. Vikram Patel, M.Tech, Ph.D. — 20 years
Prof. Sangeeta Rao; M.E. (Thermal) - 13 yrs
Dr. Arun Deshpande, Ph.D. (IITK) ; Experience: 16 years

Department of Civil Engineering (2 professors):
Prof. R. K. Singh, Ph.D. - 18 yrs
Dr. Meera Joshi, M.Tech; 9 years experience
"""

# Step 1: Extract each department block
dept_pattern = r"Department of (.*?)\s*\((\d+)\s*professors?\):(.*?)(?=\nDepartment|\Z)"
departments = re.findall(dept_pattern, text, re.S)

data = []

# Step 2: Extract professors from each department
for dept_name, prof_count, prof_block in departments:
    # Regex to extract each professor's details
    prof_pattern = (
        r"(Dr\.|Prof\.)\s*([A-Za-z.\s]+)[,;—-]*\s*([A-Za-z.,()\s]+)?"
        r"(?:Experience[:\-]?\s*|Exp[:\-]?\s*|;?\s*)?(\d+)\s*(?:years|yrs)"
    )
    professors = re.findall(prof_pattern, prof_block, re.I)

    for p in professors:
        title = p[0].strip()
        name = p[1].strip()
        qualification = p[2].strip() if p[2] else "N/A"
        experience = int(p[3])

        data.append({
            "Department": dept_name.strip(),
            "Professor Count": int(prof_count),
            "Name": f"{title} {name}",
            "Qualification": qualification,
            "Experience (Years)": experience
        })

# Step 3: Convert to pandas DataFrame
df = pd.DataFrame(data)

# Step 4: Display results
print("Extracted Professor Information:\n")
print(df)

# Optional: Save to CSV
df.to_csv("professors.csv", index=False)
print("\nData saved to 'professors.csv'")

dept_pattern = r"Department of (.*?)\s*\((\d+)\s*professors?\):(.*?)(?=\nDepartment|\Z)"
prof_pattern = (
    r"(Dr\.|Prof\.)\s*([A-Za-z.\s]+)[,;—-]*\s*([A-Za-z.,()\s]+)?"
    r"(?:Experience[:\-]?\s*|Exp[:\-]?\s*|;?\s*)?(\d+)\s*(?:years|yrs)"
)

########
#Q3 stemming and lammatization
import re

text = """The students were studying different technologies that are transforming the education system.
They discovered that digital learning platforms make it easier for teachers to analyze students’ performance and provide personalized guidance.
As education evolves, learning methods are becoming more interactive and engaging."""

# Convert to lowercase
text = text.lower()

# Remove punctuation
text = re.sub(r'[^\w\s]', '', text)
print(text)

from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize

stemmer = PorterStemmer()
tokens = word_tokenize(text)

stemmed_words = [stemmer.stem(word) for word in tokens]
print("Stemming:\n", ' '.join(stemmed_words))

from nltk.stem import WordNetLemmatizer
import nltk
nltk.download('wordnet')

lemmatizer = WordNetLemmatizer()
lemmatized_words = [lemmatizer.lemmatize(word) for word in tokens]
print("Lemmatization:\n", ' '.join(lemmatized_words))
############

#Q5 web scraping a simple HTML page
# Import required libraries
from bs4 import BeautifulSoup
import pandas as pd

# Step 1: Read the HTML file
with open('courses.html', 'r', encoding='utf-8') as file:
    html_content = file.read()

# Step 2: Parse the HTML content using BeautifulSoup
soup = BeautifulSoup(html_content, 'html.parser')

# Step 3: Find all course divs
courses = soup.find_all('div', class_='course')

# Step 4: Extract required information
course_data = []
for course in courses:
    name = course.find('h2').text.strip()
    duration = course.find('p', text=lambda t: 'Duration:' in t).text.replace('Duration:', '').strip()
    fees = course.find('p', text=lambda t: 'Fees:' in t).text.replace('Fees:', '').strip()
    trainer = course.find('p', text=lambda t: 'Trainer:' in t).text.replace('Trainer:', '').strip()
    
    # Append extracted data
    course_data.append({
        'Course Name': name,
        'Duration': duration,
        'Fees': fees,
        'Trainer Name': trainer
    })

# Step 5: Create a pandas DataFrame
df = pd.DataFrame(course_data)

# Step 6: Display the DataFrame
print("Extracted Course Details:\n")
print(df)

# Step 7: (Optional) Save the data into a CSV file
df.to_csv('courses.csv', index=False)
print("\nData saved to 'courses.csv'")

#Q4
import pandas as pd
from sklearn.preprocessing import OneHotEncoder
from sklearn.feature_extraction.text import CountVectorize

corpos='''Artificial Intelligence is reshaping industries across the world.
Machine learning models help organizations make better decisions using data.
Deep learning allows systems to recognize images, understand language, and even drive cars
autonomously.
AI is becoming an essential part of modern technology'''

from sklearn.feature_extraction.text import CountVectorizer

# Join tokenized sentences back for vectorization
sentences_joined = [' '.join(s) for s in tokenized_sentences]

cv = CountVectorizer(binary=True)
X = cv.fit_transform(sentences_joined)

print("Vocabulary:", cv.get_feature_names_out())
print("\nOne-Hot Encoded Matrix:\n", X.toarray())

###########

















