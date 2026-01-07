import random
import re
from collections import defaultdict

def preprocess_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z\s]', '', text)
    return text.split()

def build_ngram_model(words, n=5):
    model = defaultdict(list)
    for i in range(len(words) - n + 1):
        context = tuple(words[i:i+n-1])
        next_word = words[i+n-1]
        model[context].append(next_word)
    return model

def generate_text(model, start_words, length=50):
    current = tuple(start_words)
    result = list(current)
    for _ in range(length):
        if current not in model:
            break
        next_word = random.choice(model[current])
        result.append(next_word)
        current = tuple(result[-4:])
    return ' '.join(result)

if __name__ == "__main__":
    with open("poe.txt", "r", encoding="utf-8") as f:
        text = f.read()

    words = preprocess_text(text)
    model = build_ngram_model(words, n=5)

    start_words = ["once", "upon", "a", "midnight"]
    output = generate_text(model, start_words, length=5)

    print("\nGenerated Text:\n")
    print(output)

