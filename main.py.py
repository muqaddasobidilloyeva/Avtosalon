
menyu = {
    "ovqatlar": {
        "Osh": 35000, "Lagmon": 30000, "Manti": 30000, "Somsa": 10000,
        "Shashlik": 15000, "Kabob": 25000, "Mastava": 22000, "Sho'rva": 24000,
        "Dimlama": 32000, "Norin": 30000, "Chuchvara": 26000, "Beshbarmoq": 38000,
        "Burger": 27000, "Pitsa": 55000, "Lavash": 25000, "Xot-dog": 18000,
        "Kotlet": 20000, "Tovuq qovurma": 36000, "Baliq": 45000, "Qozon kabob": 48000
    },
    "ichimliklar": {
        "Choy": 5000, "Kofe": 12000, "Kola": 10000, "Fanta": 10000,
        "Sprite": 10000, "Suv": 4000, "Sharbat": 12000, "Kompot": 8000,
        "Ayron": 7000, "Limonad": 14000
    },
    "salatlar": {
        "Achichuk": 10000, "Sezar": 30000, "Yunon": 25000, "Olivye": 20000,
        "Vitamin": 15000, "Karam": 12000, "Bodring-pomidor": 13000, "Tovuqli": 28000
    }
}

bolimlar = ["ovqatlar", "ichimliklar", "salatlar"]

jami = 0
buyurtma = []
birinchi_marta = True

print("========== XUSH KELIBSIZ! ==========")
while True:
    if birinchi_marta:
        print("\nNimalar xohlaysiz? (bir nechta bo'lsa probel bilan yozing, masalan: 1 2)")
    else:
        print("\nYana nimadir xohlaysizmi? (masalan: 1 3)")

    print("1 - Ovqatlar")
    print("2 - Ichimliklar")
    print("3 - Salatlar")

    if not birinchi_marta:
        print("0 - Hech narsa kerak emas, hisob-kitob")

    tanlov = input("Tanlang: ")

    if tanlov == "0" and not birinchi_marta:
        break

    tanlovlar = tanlov.split()

    togri = len(tanlovlar) > 0
    for t in tanlovlar:
        if t != "1" and t != "2" and t != "3":
            togri = False

    if not togri:
        if birinchi_marta:
            print("Noto'g'ri tanlov, 1 dan 3 gacha son kiriting!")
        else:
            print("Noto'g'ri tanlov, 0 dan 3 gacha son kiriting!")
        continue

    # Tanlangan har bir bo'limni birin-ketin ochamiz
    for t in tanlovlar:
        bolim = bolimlar[int(t) - 1]
        royxat = list(menyu[bolim].items())

        print("\n---", bolim.upper(), "---")
        for i in range(len(royxat)):
            print(i + 1, "-", royxat[i][0], "-", royxat[i][1], "so'm")

        # Bir nechta taom raqamini birdan olamiz
        raqamlar = input("Raqamlarini yozing (masalan: 1 5 7): ").split()

        # Har bir taom raqami uchun
        for r in raqamlar:
            if r.isdigit() and 1 <= int(r) <= len(royxat):
                nom = royxat[int(r) - 1][0]
                narx = royxat[int(r) - 1][1]

                soni_matn = input(nom + " nechta (porsiya/dona)? ")

                if soni_matn.isdigit() and int(soni_matn) > 0:
                    soni = int(soni_matn)
                    summa = narx * soni
                    jami = jami + summa
                    buyurtma.append((nom, soni, summa))
                    print("Qo'shildi:", nom, "x", soni, "=", summa, "so'm")
                    birinchi_marta = False
                else:
                    print("Soni noto'g'ri, bu taom qo'shilmadi")
            else:
                print(r, "- bunday raqam yo'q!")

# Chek
print("\n========== CHEK ==========")
for nom, soni, summa in buyurtma:
    print(nom, "x", soni, "=", summa, "so'm")
print("--------------------------")
print("Jami:", jami, "so'm")

if jami > 200000:
    chegirma = jami * 10 // 100
    tolash = jami - chegirma
    print("Chegirma (10%):", chegirma, "so'm")
    print("TO'LASH KERAK:", tolash, "so'm")
else:
    print("TO'LASH KERAK:", jami, "so'm")