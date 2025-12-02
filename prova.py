import nltk
from nltk.corpus import stopwords
from nltk.util import ngrams
from collections import Counter

corpus = "Leite Integral sem Lactose 1L"

tokens = nltk.word_tokenize(corpus.lower())
stopwords_list = stopwords.words('portuguese')

twitter = nltk.TweetTokenizer()

twitt = twitter.tokenize(corpus)

filtered_words = []
for i in range(len(tokens)):
    if tokens[i] not in stopwords_list:
        filtered_words.append(tokens[i])
        
remade = ' '.join(set(filtered_words))

bigrams = list(ngrams(tokens, 2))
frequencias = Counter(bigrams)

print(remade)
print(frequencias.most_common(5))
print(twitt)