# -*- coding: utf-8 -*-
"""
Created on Tue Oct 14 09:30:06 2025

@author: sumed
"""

import re
sentence5 = 'Sharat tweeted, "Witnessing 70th Republic Day of India from Rajpath, \
New Delhi. Mesmerizing performance by Indian Army! Awesome airshow! @india_official \
@indian_army #India #70thRepublic_Day. For more photos ping me sharat@photoking.com :)"'

re.sub(r'([^\s\w]|_)+','',sentence5).split()

#extracting n-grams
#n-grams can ve extracted from 3 different techniques:
#listed below re:
#extracting n-grams using customed defined function
import re   
def n_grams_extractor(input_str,n):
    tokens=re.sub(r'[^\s\w]|_)+','',input_str.split())
    for i in range(len(tokens)-n+1):
        print(tokens[i:i+n])
        
n_grams_extractor('The cute littele boy is playing with the kitten.',2)
n_grams_extractor('The cute littele boy is playing with the kitten.',3)
#########333
#natural laguage tool kit
from nltk import ngrams
list(ngrams('The cute little boy is playing with the kitten.'.split(),2))
list(ngrams('The cute little boy is playing with the kitten.'.split(),3))

#extracting n-grams using textblot
#python-m 
from textblob import TextBlob
blob=TextBlob("The cute littele boy is playing with the kitten.")
blob.ngrams(n=2)

from tensorflow.keras.preprocessing.text import text_to_word_sequence
from textblob import TextBlob

tweet='Sharat tweeted,"witnessing 70th Republic Day of India from Rajpath'
sentence="Keras is a deep learning API written in Python."
#Tokenization with keras
keras_tokens=text_to_word_sequence(tweet)
print("Keras tokens:",keras_tokens)
#####################
#Tokenization
#tweet tokenizer
sentence5='dr.Satish treated me'
from nltk.tokenize import TweetTokenizer
tweet_tokenizer=TweetTokenizer()
tweet_tokenizer.tokenize(sentence5)

########3
#2.MWE Tokenizer (Multi-word Expression)
sentence5 = 'Sharat tweeted, "Witnessing 70th Republic Day of India from Rajpath, \
New Delhi. Mesmerizing performance by Indian Army! Awesome airshow! @india_official \
@indian_army #India #70thRepublic_Day. For more photos ping me sharat@photoking.com :)"'

from nltk.tokenize import MWETokenizer
mwe_tokenizer=MWETokenizer([('Republic','Day')])
mwe_tokenizer.add_mwe(('Indian','Army'))
mwe_tokenizer.tokenize(sentence5.split())
mwe_tokenizer.tokenize(sentence5.replace('!','').split())

#########################

#3.Regexp Tokenizer
from nltk.tokenize import RegexpTokenizer
reg_tokenizer=RegexpTokenizer('\w+|\$[\d.]+|\s')
reg_tokenizer.tokenize(sentence5)

#4.whitespace Tokenizer
from nltk.tokenize import WhitespaceTokenizer
wh_tokenizer=WhitespaceTokenizer()
wh_tokenizer.tokenize(sentence5)

#5.wordPunct Tokenizer
from nltk.tokenize import WordPunctTokenizer
wp_tokenizer=WordPunctTokenizer()
wp_tokenizer.tokenize(sentence5)

#Stemming
#Regex Stemmer
sentence6="I love playing Cricket.Cricket players practice hard to their innings"
from nltk.stem import RegexpStemmer
regex_stemmer=RegexpStemmer('ing$')
' '.join([regex_stemmer.stem(wd) for wd in sentence6.split()])
#porter Stemmer
sentence7 = "Before eating, it would be nice to sanitize your hands with a sanitizer"
from nltk.stem.porter import PorterStemmer
ps_stemmer=PorterStemmer()
' '.join([ps_stemmer.stem(wd) for wd in sentence7.split()])

#Lemmatization
import nltk
from nltk.stem import WordNetLemmatizer
from nltk import word_tokenize
nltk.download('wordnet')
lemmatizer=WordNetLemmatizer() 
sentence8 = "The codes executed today are far better than what we execute generally."
' '.join([lemmatizer.lemmatize(word) for word in word_tokenize(sentence8)])

#Singularize & Pluralize words
from textblob import TextBlob
sentence9=TextBlob('she sells seashells on the seashore')
sentence9.words[2].singularize()
sentence9.words[5].pluralize()

from deep_translator import GoogleTranslator
#language Translation
#spanish -> English
translation1=GoogleTranslator(source='es',target='en').translate("muy bien")
print("Spanish to English:",translation1)
#english to hindi
translation2=GoogleTranslator(source='en',target='hi').translate("good night")
print("English to Hindi:",translation2)

#custom stop words removal
from nltk import word_tokenize
sentence9="she sells seashells on the seashore"
custom_stop_word_list=['she','on','the','am','is','not']
' '.join([word for word in word_tokenize(sentence9) if word.lower() not in custom_stop_word_list])

import  pandas as pd

df = pd.DataFrame([['The vaccine for covid-19 will be announced on 1st August.'],
                   ['Do you know how much expectation the world population is having from this research?'],
                   ['This risk of virus will end on 31st July.']])

df.columns=['text']
df

#
from textblob import textBlob
df['number_of_words']=df['text'].apply(lambda x : len(TextBlob(x).words))
#polarity
df['polarity']=df['text'].apply(lambda x: TextBlob(str(x)).sentiment.polarity)
df['polarity']


#subjectivity
df['subjectivity']=df['text'].apply(lambda x:TextBlob(str(x)).sentiment.subjectivity)
df['subjectivity']


from langdetect import detect
import  pandas as pd

df = pd.DataFrame({
    'text': [
        "Hello, how are you?",
        "Hola, ¿cómo estás?",
        "Bonjour tout le monde"
    ]
})

df['language']=df['text'].apply(lambda x: detect(str(x)))
print(df[['text','language']])

'''
code  - language
'en'--English
'es'--spanish
'fr'--french
'de'--German
'hi'--Hindi
'zh'--Chinese
'ar'--arabic
'ru'--Russian
'ja'--japaneese
'''

from sklearn.preprocessing import OneHotEncoder
import pandas as pd

#sample data
data=pd.DataFrame({'City':['Mumbai','Pune','Delhi','Mumbai']})
print("original Data:")
print(data)

encoder=OneHotEncoder()

encoded=encoder.fit_transform(data[['City']].toarray())
encoded_df=pd.DataFrame(encoded,columns=encoder.get_feature_names_out(['City']))                              

print("\nAfter One-Hot Encoding:")
print(encoded_df)


from sklearn.feature_extraction.text import CountVectorizer
import pandas as pd


sentence=[
    "I love data science",
    "I love Python",
    "python is great for data science"]

vectorizer =CountVectorizer()

x=vectorizer.fit_transform(sentence)

bow_df=pd.DataFrame(x.toarray(), columns=vectorizer.get_feature_names_out())

print("Vocabulary:",vectorizer.get_feature_names_out())
print("\nBag of words Representation:")
print(bow_df)

#bag of words
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer

corpus = ['At least seven Indian pharma companies are working to develop a vaccine against coronavirus',
'the deadly virus that has already infected more than 14 million globally.',
'Bharat Biotech, Indian Immunologicals, are among the domestic pharma firms working on the coronavirus vaccines in India.'
]

bag_of_words_model=CountVectorizer()
print(bag_of_words_model.fit_transform(corpus).todense())

bag_of_word_df=pd.DataFrame(bag_of_words_model.fit_transform(corpus).todense())
bag_of_word_df.columns=sorted(bag_of_words_model.vocabulary_)
bag_of_word_df.head()

#bag of word model
bag_of_words_model_small=CountVectorizer(max_features=5)
bag_of_word_df_small=pd.DataFrame(bag_of_words_model_small.fit_transform(corpus).todense())
bag_of_word_df_small.columns=sorted(bag_of_words_model_small.vocabulary_)
bag_of_word_df_small.head()



import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

corpus = ['At least seven Indian pharma companies are working to develop a vaccine against coronavirus',
'the deadly virus that has already infected more than 14 million globally.',
'Bharat Biotech, Indian Immunologicals, are among the domestic pharma firms working on the coronavirus vaccines in India.'
]

tfidf_model=TfidfVectorizer()
print(tfidf_model.fit_transform(corpus).todense())

tfidf_df=pd.DataFrame(tfidf_model.fit_transform(corpus).todense())
tfidf_df.columns=sorted(tfidf_model.vocabulary_)
tfidf_df.head()

tfidf_model_small=TfidfVectorizer(max_features=5)
tfidf_df_small=pd.DataFrame(tfidf_model_small.fit_transform(corpus).todense(
    ))



##########

from gensim.models import Word2Vec
sentences = [
    ["Dhoni", "is", "a", "fit", "person"],
    ["Cummins", "is", "a", "fit", "person"],
    ["Australia", "is", "a", "country"],
    ["Australia", "has", "a", "government"],
    ["Dhoni", "and", "Cummins", "play", "cricket", "for", "their", "countries"]
]

model=Word2Vec(sentences,vector_size=5,window=3,min_count=1,workers=1,seed=42)


print("word Embedding:\n")
print("Dhoni:",model.wv["Dhoni"])
print("Cummins:",model.wv["Cummins"])
print("Australia:",model.wv["Australia"])

print("\nAll words in vocabulary:",list(model.wv.index_to_key))


from gensim.models import Word2Vec
model=Word2Vec(sentences,vector_size=10,window=3,min_count=1,workers=1,seed=42)

print("word vector for 'Dhoni':")
print(model.wv["Dhoni"])

print("\nMost similar to'Dhoni':")
print(model.wv.most_similar("Dhoni"))

print("\nMost similar to 'Australia':")
print(model.wv.most_similar("Australia"))

print("\nSimilarity between Dhoni and Cummins:",model.wv.similarity("Dhoni","Cummins"))
print("Similarity between Dhoni and Australia:",model.wv.similarity("Dhoni","Australia"))


##############
from nltk import word_tokenize
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrices.pairwise import cosine_similarity

lemmatizer=WordNetLemmatizer()
pair1=["Do you have Covide-19","your body temperature will tell you"]
pair2=["I travelled to Malaysia.","where did you travel?"]
pair3=["He is a programmer","Is he not a programmer?"]

def extract_text_similarity_jaccard(text1,text2):
    
    words_text1=[lemmatizer.lemmatize(word.lower()) for word in word_tokenize(text1)]
    
    words_text2=[lemmatizer.lemmatize(word.lower()) for word in word_tokenize(text2)]
    intersection=len(set(words_text1).intersection(set(words_text2)))
    union=len(set(words_text1).union(set(words_text2)))

    jaccard_sim=intersection/union if union>0 else 0
    return jaccard_sim


print("Jaccard Similarity:")
print("pair1:",extract_text_similarity_jaccard(pair1[0],pair[1]))
print("pair2:",)




corpous=[pair[0],pair1[1],pair2[0],pair2[1],pair3[0],pair3[1]]
tfidf_model=TfidfVectorizer()
tfidf_results=tfidf_model.fit_transform(corpus)
print("\nCosine Similarity:")
print("pair 1:",cosine_similarity(tfidf_results[0],tfidf_results[1]))






