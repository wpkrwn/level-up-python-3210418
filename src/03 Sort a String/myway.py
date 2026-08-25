import re

def sort_words(name):
  words = re.findall(r"[a-zA-Z]+",name)
  words.sort(key=str.casefold)
  return " ".join(words)

print(sort_words("banana ORANGE apple"))