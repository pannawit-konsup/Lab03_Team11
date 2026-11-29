def clean_text(text):
    return " ".join(text.split())

print(clean_text("  hello   world  "))  # hello world
print(clean_text("a   b  "))            # a b