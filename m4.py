def talabalarni_tahlil_qil(talabalar: list[dict], otish_bali: float = 60.0) -> dict:
    ortacha_ballar = {}
    otgan_talabalar = []

    for talaba in talabalar:
        ism = talaba["ism"]
        baholar = talaba["baholar"]
        ortacha = sum(baholar) / len(baholar) if baholar else 0
        ortacha_ballar[ism] = round(ortacha, 2)
        if ortacha >= otish_bali:
            otgan_talabalar.append(ism)

    eng_yaxshi_talaba = max(ortacha_ballar, key=ortacha_ballar.get) if ortacha_ballar else None

    return {
        "ortacha_ballar": ortacha_ballar,
        "eng_yaxshi_talaba": eng_yaxshi_talaba,
        "otgan_talabalar": otgan_talabalar,
    }


malumotlar = [
    {"ism": "Ali", "baholar": [80, 90, 85]},
    {"ism": "Vali", "baholar": [50, 55, 60]},
    {"ism": "Zarina", "baholar": [95, 92, 98]},
]

natija = talabalarni_tahlil_qil(malumotlar)
print(natija)