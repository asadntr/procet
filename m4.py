import json

with open("students.json", "r", encoding="utf-8") as fayl:
    talabalar = json.load(fayl)

eng_yaxshi = talabalar[0]
eng_past = talabalar[0]
jami_baho = 0

for talaba in talabalar:
    if talaba["grade"] > eng_yaxshi["grade"]:
        eng_yaxshi = talaba
    if talaba["grade"] < eng_past["grade"]:
        eng_past = talaba
    jami_baho += talaba["grade"]

ortacha = round(jami_baho / len(talabalar), 1)

print(f"Eng yaxshi talaba: {eng_yaxshi['name']} - {eng_yaxshi['grade']}")
print(f"Eng past baho: {eng_past['name']} - {eng_past['grade']}")
print(f"O'rtacha baho: {ortacha}")


