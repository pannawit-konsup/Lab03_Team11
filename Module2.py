def reverse_words(text):
    return " ".join(text.split()[::-1])


print(reverse_words("hello first year"))
print(reverse_words("a b"))