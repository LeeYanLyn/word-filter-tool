import nltk
from nltk.corpus import words, names, stopwords
from nltk import pos_tag
import wordfreq

print("Testing word filter...")
print("Total words in corpus:", len(words.words()))
print("Sample words:", words.words()[:5])

test_words = ["test", "apple", "hello", "world", "abcd"]
for w in test_words:
    freq = wordfreq.zipf_frequency(w, 'en')
    print(f"{w}: freq={freq}")
