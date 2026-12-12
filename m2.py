def find_top_seller(products: dict, sales: dict) -> str:
    eng_kop_mahsulot = ""
    eng_katta_tushum = 0

    for mahsulot, narx in products.items():
        tushum = narx * sales[mahsulot]
        if tushum > eng_katta_tushum:
            eng_katta_tushum = tushum
            eng_kop_mahsulot = mahsulot

    return eng_kop_mahsulot


print(find_top_seller(
    {"Olma": 5000, "Banan": 8000, "Uzum": 7000},
    {"Olma": 10,   "Banan": 5,    "Uzum": 8}
))