#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import re
import nltk
import os
from nltk.corpus import words, names, stopwords
from nltk import pos_tag
import wordfreq

BLACKLIST = {
    'abba','abby','alan','alex','anna','aron','aziz','baba','babe','dave','elon','emma',
    'erin','eric','faye','greg','jack','jane','jeff','jess','jill','josh','juan','kate',
    'kyle','lisa','mark','matt','mike','ryan','sara','zach','zane','zhao','xiao','yuri',
    'aclu','asap','asus','audi','cctv','cnbc','csgo','ebay','gmt','hdmi','ikea','ipad',
    'ipod','lmao','nypd','rsvp','sony','ucla','xbox','wwii','youtube',
    'alma','avec','bono','loch','pizza','sushi','tofu','yoga',
    'ahhh','ahem','awww','blah','haha','hmmm','oops','phew','shhh','yeah',
    'aint','alot','clit','cock','cunt','dick','milf','porn','tits','dont','isnt',
    'zhao','wang','zhang','liu','chen','yang','huang'
}

def download_nltk():
    nltk.download(['words','names','stopwords','averaged_perceptron_tagger'], quiet=True)
download_nltk()

def is_proper(word):
    if word.lower() in {n.lower() for n in names.words()}: return True
    try:
        tag = pos_tag([word])[0][1]
        if tag in ['NNP','NNPS']: return True
    except:
        pass
    return False

def is_bad_word(word):
    return word in BLACKLIST

def is_abbr(word):
    if word.isupper() and len(word)>=2: return True
    if re.search(r'[A-Z][a-z]+[A-Z]', word): return True
    return False

def is_foreign(word):
    if re.search(r'[àâäéèêëîïôöù]', word, re.I): return True
    return False

def is_common(word):
    return wordfreq.zipf_frequency(word, 'en') >= 3.0

def filter_words(length):
    raw = {w.lower() for w in words.words() if len(w)==length and w.isalpha()}
    stop = set(stopwords.words('english'))
    
    valid = []
    for w in sorted(raw):
        if w in stop: continue
        if is_bad_word(w): continue
        if is_abbr(w): continue
        if is_proper(w): continue
        if is_foreign(w): continue
        if not is_common(w): continue
        valid.append(w)
    return valid

if __name__ == "__main__":
    LEN = 4
    res = filter_words(LEN)
    print("Final %d letter pure words (total %d)" % (LEN, len(res)))
    print("First 20 words:", ' '.join(res[:20]))
    
    filepath = os.path.join(os.path.dirname(__file__), '%d_letter_pure_words.txt' % LEN)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write('\n'.join(res))
    print("Results saved to:", filepath)
