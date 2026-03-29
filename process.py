from typing import Any


import re
from SimpleTokenizerV1 import SimpleTokenizerV1

with open("the-verdict.txt", "r", encoding="utf-8") as f:
    raw_text = f.read()
    preprocessed = re.split(r'([,.:;?_!"()\']|--|\s)', raw_text)
    preprocessed = [item.strip() for item in preprocessed if item.strip()]

    all_words = sorted(set[str](preprocessed))
    vocab = {token: integer for integer, token in enumerate[str](all_words)}

    tokenizer = SimpleTokenizerV1(vocab)
    text = "Hello, do you like tea?"
    print(tokenizer.encode(text))