def count_words(words):

    freq = {}

    for word in words:
        word = word.lower()
        if word in freq:
            freq[word] += 1
        else:
            freq[word] = 1

    return freq


words = list(input("Enter a sentence: ").split())
result = count_words(words)

print("Frequency: ")
for word, count in result.items():
    print(f"    {word} : {count}")