import random
def geometrik_monte_carlo(deneme_adedi):
    halka_alani_sayaci = 0
    ic_daire_sayaci = 0

    for _ in range(deneme_adedi):
        x_koordinat = random.uniform(0, 10)
        y_koordinat = random.uniform(0, 10)

        orijin_uzaklik_kare = x_koordinat ** 2 + y_koordinat ** 2

        if orijin_uzaklik_kare <= 1:
            ic_daire_sayaci += 1

        elif 4 <= orijin_uzaklik_kare < 9:
            halka_alani_sayaci += 1

    if ic_daire_sayaci > 0:
        hesaplanan_oran = halka_alani_sayaci / ic_daire_sayaci
    else:
        hesaplanan_oran = 0.0

    print(halka_alani_sayaci)
    print(ic_daire_sayaci)
    print(hesaplanan_oran)

geometrik_monte_carlo(100000)