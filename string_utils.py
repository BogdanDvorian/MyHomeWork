def reverse_string(s):
    if not isinstance(s, str):
        raise TypeError("Очікується рядок")
    return s[::-1]

def count_words(sentence):
    if not isinstance(sentence, str):
        raise TypeError("Очікується рядок")
    return len(sentence.split())

def unique_values(seq):
    if not isinstance(seq, list):
        raise TypeError("Очікується список")
    return list(set(seq))

