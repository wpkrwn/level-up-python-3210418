import re

def is_palindrome(name):
  word_raw = re.sub(r"[^a-zA-z]","", name).lower()
  word = re.sub(r"[^a-zA-z]","", name).lower()

  check_palindrome = [] 
  while len(word) > 1:
    if word[0] == word[-1]:
      check_palindrome.append(word)
      word = word[1:len(word)-1]
    else:
      return False
  if check_palindrome[0] == word_raw:
    return True
   
print(is_palindrome("Go hang a salami - I'm a lasagna hog."))

