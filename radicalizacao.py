import nltk
from nltk.corpus import stopwords
from nltk.stem.snowball import SnowballStemmer
from nltk.util import ngrams
from collections import Counter

corpus = "Os meninos estavam correndo rapidamente enquanto os cachorros corriam atrás deles. A melhor corrida foi a mais rápida!"

tokens = nltk.word_tokenize(corpus.lower())
stopwords_list = stopwords.words('portuguese')
stemmer = SnowballStemmer('portuguese')

palavras_filtradas = []
for i in range(len(tokens)):
    if tokens[i] not in stopwords_list:
        palavras_filtradas.append(tokens[i])
    
palavras_radicalizadas = [stemmer.stem(palavra) for palavra in palavras_filtradas]
    
print(palavras_filtradas)
print(palavras_radicalizadas)