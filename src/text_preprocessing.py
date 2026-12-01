import re
def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-zA-Z0-9\s]", "", text)
    return text
def tokenize_text(text):
    tokens = text.split()
    return tokens
def remove_stop_words(tokens):
    stop_words = {"i", "am", "in", "and", "the", "is"}
    filtered_tokens = []
    for word in tokens:
        if word.lower() not in stop_words:
            filtered_tokens.append(word)
    return filtered_tokens
def preprocess_text(text):
    cleaned_text = clean_text(text)
    tokens = tokenize_text(cleaned_text)
    filtered_tokens = remove_stop_words(tokens)
    return filtered_tokens
