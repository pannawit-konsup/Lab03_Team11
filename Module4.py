def capitalize_words(text):
    return " ".join(word.capitalize() for word in text.split())

# ส่วนตัวอย่างการใช้งาน (จะรันเฉพาะตอนสั่งรันไฟล์นี้โดยตรง)
if __name__ == "__main__":
    print(capitalize_words("hello first year"))  # "Hello First Year"
    print(capitalize_words("a b"))               # "A B"