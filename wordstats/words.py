"""Splitting a line of text into words (step 1)."""


def split_words(line: str) -> list[str]:
    """Returns the words of the line, in order, as they are written.

    A word is a run of letters, digits and apostrophes ('). Every other character ends a word.
    Apostrophes at the start or the end of a word are not part of it. For example,
    split_words("'Ahoy', said the keeper's son.") is ["Ahoy", "said", "the", "keeper's", "son"].
    """
    words = []
    word = ""
    for char in line:
        if char.isalnum() or char == "'":
            word += char
        else:
            word = word.strip("'")
            if not word == "":
                words.append(word)
            word = ""

    # Adding the last word
    if not word == "":
        word.strip("'")
        words.append(word)

    return words
