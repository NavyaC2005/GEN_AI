import re
import string
import emoji
import contractions
from textblob import TextBlob


class TextCleaner:

    def __init__(self, data):
        self.data = data

    # 1. Convert text to lowercase
    def lowercase(self):
        self.data = self.data.lower().strip()

    # 2. Remove extra spaces
    def remove_extra_spaces(self):
        self.data = re.sub(r"\s+", " ", self.data).strip()

    # 3. Remove special characters except .
    def remove_special_characters(self):
        self.data = re.sub(r"[^a-zA-Z0-9 .]", "", self.data)

    # 4. Remove URLs
    def remove_urls (self):
        self.data = re.sub(
            r"https?://\S+|www\.\S+",
            "",
            self.data
        )

    # 5. Remove HTML tags
    def remove_html_tags(self):
        self.data = re.sub(r"<[^>]+>", " ", self.data)

    # 6. Remove duplicate sentences / paragraphs
    def remove_duplicate_sentences(self):
        data_split = re.split(r"\n\n", self.data)

        updated_data = []

        for data in data_split:
            if data not in updated_data:
                updated_data.append(data)

        self.data = " ".join(updated_data)

    # 7. Remove emojis
    def remove_emojis(self):
        self.data = emoji.replace_emoji(self.data, "")

    # 8. Expand contractions
    def expand_contractions(self):
        self.data = contractions.fix(self.data)

    # 9. Correct spelling mistakes
    def correct_spelling(self):
        text = TextBlob(self.data)
        self.data = str(text.correct())

    # 10. Remove punctuation
    def remove_punctuation(self):
        punc = string.punctuation
        self.data = re.sub(f"[{re.escape(punc)}]", "", self.data)

    # 11. Return final cleaned text
    def get_cleaned_text(self):

        self.lowercase()
        self.remove_extra_spaces()
        self.remove_special_characters()
        self.remove_urls()
        self.remove_html_tags()
        self.remove_duplicate_sentences()
        self.remove_emojis()
        self.expand_contractions()
        self.correct_spelling()
        self.remove_punctuation()

        return self.data



data = open("note.txt").read(  )

obj = TextCleaner(data)

# result = obj.get_cleaned_text()
result = obj.remove_emojis()
print(result)