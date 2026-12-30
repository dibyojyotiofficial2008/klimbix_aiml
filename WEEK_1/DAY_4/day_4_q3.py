sentence = input("Enter a sentence: ")

words = sentence.split()
word_counts = {}

for i in words:
    if i in word_counts:
        word_counts[i] += 1
    else:
        word_counts[i] = 1

print("Word counts:", word_counts)
