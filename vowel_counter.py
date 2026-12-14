count_vowel=0

word=input("enter the word:")

for i in word:
    if i in "aeiouAEIOU" :
            count_vowel+=1
print(count_vowel)
