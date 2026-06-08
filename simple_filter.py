import nltk
from nltk.corpus import words, names, stopwords
import wordfreq

print("Starting filter...")

# Load data
all_words_3 = set([w.lower() for w in words.words() if len(w)==3 and w.isalpha()])
all_words_5 = set([w.lower() for w in words.words() if len(w)==5 and w.isalpha()])
print("Total 3-letter words:", len(all_words_3))
print("Total 5-letter words:", len(all_words_5))

# Apply filters
stop = set(stopwords.words('english'))
names_set = {n.lower() for n in names.words()}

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

# Process 3-letter words
valid_3 = []
for w in sorted(all_words_3):
    if w in stop: continue
    if w in BLACKLIST: continue
    if w.isupper() and len(w)>=2: continue
    if w in names_set: continue
    if wordfreq.zipf_frequency(w, 'en') < 3.0: continue
    valid_3.append(w)

print("\n3-letter words:", len(valid_3))
print("First 20:", valid_3[:20])

with open('3_letter_pure_words.txt', 'w') as f:
    f.write('\n'.join(valid_3))
print("Saved to 3_letter_pure_words.txt")

# Process 5-letter words
valid_5 = []
for w in sorted(all_words_5):
    if w in stop: continue
    if w in BLACKLIST: continue
    if w.isupper() and len(w)>=2: continue
    if w in names_set: continue
    if wordfreq.zipf_frequency(w, 'en') < 3.0: continue
    valid_5.append(w)

print("\n5-letter words:", len(valid_5))
print("First 20:", valid_5[:20])

with open('5_letter_pure_words.txt', 'w') as f:
    f.write('\n'.join(valid_5))
print("Saved to 5_letter_pure_words.txt")
