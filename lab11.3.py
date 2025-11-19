
import matplotlib.pyplot as plt
import string
from collections import Counter
from nltk.corpus import gutenberg, stopwords
from nltk.tokenize import word_tokenize


text_id = 'austen-emma.txt'
text = gutenberg.raw(text_id)

print(f"Аналіз тексту: {text_id}")
print("=" * 50)


words = word_tokenize(text)
word_count = len(words)
print(f"1. Загальна кількість слів у тексті: {word_count:,}")
print()


word_freq = Counter(words)
top_10_words = word_freq.most_common(10)

print("2. 10 найбільш вживаних слів (оригінальний текст):")
for i, (word, count) in enumerate(top_10_words, 1):
    print(f"   {i:2}. {word:15} - {count:5} разів")


plt.figure(figsize=(12, 6))
words_orig, counts_orig = zip(*top_10_words)
plt.bar(words_orig, counts_orig, color='skyblue', alpha=0.7)
plt.title('10 найбільш вживаних слів (оригінальний текст)', fontsize=14)
plt.xlabel('Слова', fontsize=12)
plt.ylabel('Частота використання', fontsize=12)
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()
print()


stop_words = set(stopwords.words('english') + list(string.punctuation))


filtered_words = [
    word.lower() for word in words
    if word.lower() not in stop_words
    and word not in string.punctuation
    and word.isalpha()
]

print(f"3. Кількість слів після видалення стоп-слів та пунктуації: {len(filtered_words):,}")
print()


filtered_word_freq = Counter(filtered_words)
top_10_filtered = filtered_word_freq.most_common(10)

print("4. 10 найбільш вживаних слів (після очищення):")
for i, (word, count) in enumerate(top_10_filtered, 1):
    print(f"   {i:2}. {word:15} - {count:5} разів")

plt.figure(figsize=(12, 6))
words_filt, counts_filt = zip(*top_10_filtered)
plt.bar(words_filt, counts_filt, color='lightgreen', alpha=0.7)
plt.title('10 найбільш вживаних слів (після видалення стоп-слів та пунктуації)', fontsize=14)
plt.xlabel('Слова', fontsize=12)
plt.ylabel('Частота використання', fontsize=12)
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

print("\n" + "=" * 50)
print("Додаткова інформація:")
print(f"Унікальні слова в оригінальному тексті: {len(set(words)):,}")
print(f"Унікальні слова після очищення: {len(set(filtered_words)):,}")
print(f"Відсоток скорочення: {((len(words) - len(filtered_words)) / len(words) * 100):.1f}%")