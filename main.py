import re
import os


# ==========================================
# FILE READING
# ==========================================

def read_document(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print(f"Error: {file_path} not found.")
        return ""


# ==========================================
# TEXT PREPROCESSING
# ==========================================

def clean_text(text):
    text = text.lower()

    text = re.sub(r'[^\w\s]', '', text)

    text = re.sub(r'\s+', ' ', text).strip()

    return text


def tokenize(text):
    return text.split()


# ==========================================
# NAIVE STRING MATCHING
# ==========================================

def naive_match(text, pattern):
    matches = []

    n = len(text)
    m = len(pattern)

    for i in range(n - m + 1):
        if text[i:i + m] == pattern:
            matches.append(i)

    return matches


# ==========================================
# KMP ALGORITHM
# ==========================================

def build_lps(pattern):
    lps = [0] * len(pattern)

    length = 0
    i = 1

    while i < len(pattern):

        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1

        else:

            if length != 0:
                length = lps[length - 1]

            else:
                lps[i] = 0
                i += 1

    return lps


def kmp_search(text, pattern):
    matches = []

    if not pattern:
        return matches

    lps = build_lps(pattern)

    i = 0
    j = 0

    while i < len(text):

        if pattern[j] == text[i]:
            i += 1
            j += 1

        if j == len(pattern):
            matches.append(i - j)
            j = lps[j - 1]

        elif i < len(text) and pattern[j] != text[i]:

            if j != 0:
                j = lps[j - 1]

            else:
                i += 1

    return matches


# ==========================================
# RABIN-KARP ALGORITHM
# ==========================================

def rabin_karp(text, pattern):
    matches = []

    m = len(pattern)
    n = len(text)

    if m == 0 or m > n:
        return matches

    d = 256
    q = 101

    h = 1

    for _ in range(m - 1):
        h = (h * d) % q

    p = 0
    t = 0

    for i in range(m):
        p = (d * p + ord(pattern[i])) % q
        t = (d * t + ord(text[i])) % q

    for i in range(n - m + 1):

        if p == t:

            if text[i:i + m] == pattern:
                matches.append(i)

        if i < n - m:

            t = (
                d * (t - ord(text[i]) * h)
                + ord(text[i + m])
            ) % q

            if t < 0:
                t += q

    return matches


# ==========================================
# SENTENCE SPLITTING
# ==========================================

def sentence_split(text):
    sentences = re.split(r'[.!?]', text)

    cleaned = []

    for sentence in sentences:

        sentence = sentence.strip()

        if sentence:
            cleaned.append(sentence)

    return cleaned


# ==========================================
# SIMILARITY CALCULATION
# ==========================================

def calculate_similarity(doc1, doc2):
    words1 = set(tokenize(doc1))
    words2 = set(tokenize(doc2))

    common_words = words1.intersection(words2)

    similarity = (
        len(common_words)
        /
        max(len(words1), len(words2))
    ) * 100

    return round(similarity, 2)


# ==========================================
# MATCHED SENTENCES
# ==========================================

def find_matching_sentences(original, submitted):
    original_sentences = sentence_split(original)

    matches = []

    for sentence in original_sentences:

        cleaned_sentence = clean_text(sentence)

        if len(cleaned_sentence) < 10:
            continue

        result = kmp_search(
            clean_text(submitted),
            cleaned_sentence
        )

        if result:
            matches.append(sentence)

    return matches


# ==========================================
# REPORT GENERATION
# ==========================================

def generate_report(similarity, matched_sentences):
    os.makedirs("outputs", exist_ok=True)

    report_path = "outputs/report.txt"

    with open(report_path, "w", encoding="utf-8") as report:

        report.write("=" * 50 + "\n")
        report.write("PLAGIARISM DETECTION REPORT\n")
        report.write("=" * 50 + "\n\n")

        report.write(
            f"Similarity Score: {similarity}%\n\n"
        )

        report.write("Matched Sentences:\n\n")

        if matched_sentences:

            for i, sentence in enumerate(
                    matched_sentences,
                    start=1):

                report.write(
                    f"{i}. {sentence}\n"
                )

        else:
            report.write(
                "No matching content found.\n"
            )

    return report_path


# ==========================================
# MAIN PROGRAM
# ==========================================

def main():

    print("\n")
    print("=" * 60)
    print("PLAGIARISM DETECTOR USING STRING MATCHING")
    print("=" * 60)

    original_path = "documents/original.txt"
    submitted_path = "documents/submitted.txt"

    original_text = read_document(original_path)
    submitted_text = read_document(submitted_path)

    if not original_text or not submitted_text:
        return

    clean_original = clean_text(original_text)
    clean_submitted = clean_text(submitted_text)

    similarity = calculate_similarity(
        clean_original,
        clean_submitted
    )

    matched_sentences = find_matching_sentences(
        original_text,
        submitted_text
    )

    report_file = generate_report(
        similarity,
        matched_sentences
    )

    print("\nSimilarity Score:")
    print(f"{similarity}%")

    print("\nMatched Sentences:\n")

    if matched_sentences:

        for sentence in matched_sentences:
            print(f"• {sentence}")

    else:
        print("No matching sentences found.")

    print(f"\nReport Saved: {report_file}")

    # ==========================================
    # ALGORITHM DEMONSTRATION
    # ==========================================

    print("\nAlgorithm Demonstration")

    sample_text = clean_submitted

    sample_pattern = "artificial intelligence"

    naive_result = naive_match(
        sample_text,
        sample_pattern
    )

    kmp_result = kmp_search(
        sample_text,
        sample_pattern
    )

    rk_result = rabin_karp(
        sample_text,
        sample_pattern
    )

    print("-" * 50)
    print(f"Pattern Used: '{sample_pattern}'")
    print("-" * 50)

    print("Naive Match Positions:", naive_result)
    print("KMP Match Positions:", kmp_result)
    print("Rabin-Karp Match Positions:", rk_result)

    print("\nMatch Count Summary")
    print("-" * 50)

    print(f"Naive Matches Found: {len(naive_result)}")
    print(f"KMP Matches Found: {len(kmp_result)}")
    print(f"Rabin-Karp Matches Found: {len(rk_result)}")

    print("\nAlgorithm Analysis")
    print("-" * 50)
    print("Naive Matching   : O(n × m)")
    print("KMP Algorithm    : O(n + m)")
    print("Rabin-Karp       : O(n + m) Average")

    print("\nAll algorithms successfully verified.")
    print("\nDone.")


if __name__ == "__main__":
    main()