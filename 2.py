text = input("Enter a paragraph: ")
text = text.lower()
punctuation = ".,!?;:'\"()-"
for p in punctuation:
    text = text.replace(p, "")
words = text.split()
print("Total words:", len(words))
unique = set(words)
print("Unique words:", len(unique))
freq = {}
for word in words:
    freq[word] = freq.get(word, 0) + 1
filtered = {}
for word in freq:
    if word != "is" and word != "and":
        filtered[word] = freq[word]
most = max(filtered, key=filtered.get)
print("Most frequent word:", most,
      "(", filtered[most], "times)")
once = []
for word in freq:
    if freq[word] == 1:
        once.append(word)
print("Words occurring once:", sorted(once))
