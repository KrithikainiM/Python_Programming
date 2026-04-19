from collections import Counter

def count_anagrams(text, pattern):
    k = len(pattern)
    pattern_count = Counter(pattern)
    window_count = Counter(text[:k])

    count = 0

    if window_count == pattern_count:
        count += 1

    for i in range(k, len(text)):
        # Add new character
        window_count[text[i]] += 1

        # Remove old character
        window_count[text[i-k]] -= 1
        if window_count[text[i-k]] == 0:
            del window_count[text[i-k]]

        if window_count == pattern_count:
            count += 1

    return count


# Example usage
text = "forxxorfxdofr"
pattern = "for"

print("Count of anagrams:", count_anagrams(text, pattern))