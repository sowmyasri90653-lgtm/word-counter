import re

def count_words(text):
    words = re.findall(r'\b\w+\b', text)
    return len(words)

def count_characters(text):
    return len(text)

def count_sentences(text):
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    return len(sentences)

def main():
    print("\n---- WORD COUNTER ----")
    file_path = input("Enter file path (or leave empty to input text manually): ")

    if file_path.strip() != "":
        try:
            with open(file_path, "r", encoding="utf-8") as file:
                text = file.read()
        except FileNotFoundError:
            print("File not found. Please try again.")
            return
    else:
        text = input("\nEnter your text here:\n")

    print("\n--- RESULTS ---")
    print(f"Words: {count_words(text)}")
    print(f"Characters: {count_characters(text)}")
    print(f"Sentences: {count_sentences(text)}")


if __name__ == "__main__":
    main()
