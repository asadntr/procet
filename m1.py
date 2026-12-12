def count_vowels_and_consonants(text: str) -> dict:
    ss = "aeiouAEIOU"
    unli = 0
    undosh = 0

    for ch in text:
        if ch.isalpha():
            if ch in ss:
                unli += 1
            else:
                undosh += 1

    return {"unli": unli, "undosh": undosh}
print(count_vowels_and_consonants("Salom Dunyo!"))