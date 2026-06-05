# -*- coding: utf-8 -*-
"""
Created on Mon Jan 19 10:43:22 2026

@author: sumed
"""
import gensim
import pandas as pd
df=pd.read_json("C:/4-NLP/cell_Phones_and_Accessories_5.json",lines=True)
df
df.shape
review_text=df.reviewText.apply(gensim.utils.simple_preprocess)

review_text
review_text.loc[0]
df.reviewText.loc[0]
model=gensim.models.Word2Vec(
    window=10,
    min_count=2,
    workers=4,
    )

model.build_vocab(review_text,progress_per=1000)

model.train(review_text,total_examples=model.corpus_count,epochs=model.epochs)
model.save("C:/4-NLP/word2vec-amazon-cell-accessories-reviews-short.model")
model.wv.most_similar("bad")
model.wv.similarity(w1="cheap",w2="inexpensive")
model.wv.similarity(w1="great",w2="good")










