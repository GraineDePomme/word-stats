"""Counting the lines, characters and words of a text (steps 2 and 3)."""

from wordstats.words import split_words


class TextStats:
    """Counts the lines, characters and words of a text, given one line at a time."""

    def __init__(self, case_sensitive: bool = False):
        """Empty statistics. When case_sensitive is False, words are counted in lower case, so
        "Tide" and "tide" are the same word."""
        self.case_sensitive = case_sensitive
        self.current_line_count = 0
        self.current_word_count = 0
        self.current_character_count = 0
        self.current_distinct_word_count = {}

    def add_line(self, line: str):
        """Adds one line of text (without its line break)."""
        self.current_line_count += 1
        words = split_words(line)

        for word in words:
            word = word if self.case_sensitive else word.lower()
            self.current_word_count += 1

            if word in self.current_distinct_word_count.keys():
                self.current_distinct_word_count[word] += 1
            else:
                self.current_distinct_word_count[word] = 1

        for _ in line:
            self.current_character_count += 1

    def line_count(self) -> int:
        """How many lines were added."""
        return self.current_line_count

    def character_count(self) -> int:
        """How many characters the lines had together, spaces included, line breaks not."""
        return self.current_character_count

    def word_count(self) -> int:
        """How many words the lines had together."""
        return self.current_word_count

    def distinct_word_count(self) -> int:
        """How many different words the lines had."""
        result = 0
        for word in self.current_distinct_word_count.keys():
            result += 1
        return result

    def count_of(self, word: str) -> int:
        """How many times the word appeared (0 if never). Ignores case unless case-sensitive."""
        words = self.current_distinct_word_count.keys()
        word = word if self.case_sensitive else word.lower()
        if word in words:
            return self.current_distinct_word_count[word]
        else:
            return 0

    def most_frequent(self, n: int, min_length: int = 1) -> list[tuple[str, int]]:
        """The n most frequent words of at least min_length characters, as (word, count) tuples:
        the most frequent first, words with the same count in alphabetical order. Fewer than n
        when there aren't that many words, and an empty list when n is 0 or less."""
        result = []
        for word, count in self.current_distinct_word_count.items():
            if len(word) >= min_length:
                result.append((word, count))
        result.sort(key=lambda x: (-x[1], x[0]), reverse=False)
        return result[:n]

    def add_all(self, other: "TextStats"):
        """Adds everything other counted to these statistics. other doesn't change."""
        # TODO: Step 3. Add other's counts to these ones, word by word.
        self.current_line_count += other.current_line_count
        self.current_word_count += other.current_word_count
        self.current_character_count += other.current_character_count
        for word, count in other.current_distinct_word_count.items():
            if word in self.current_distinct_word_count.keys():
                self.current_distinct_word_count[word] += count
            else:
                self.current_distinct_word_count[word] = count
