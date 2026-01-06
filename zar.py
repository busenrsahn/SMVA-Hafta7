import random

def zar_olasilik_simulasyonu(atilis_sayisi):
    zar_sayaclari = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0, 6: 0}

    for _ in range(atilis_sayisi):
        gelen_yuz = random.randint(1, 6)
        zar_sayaclari[gelen_yuz] += 1

    print(f"Toplam Atış: {atilis_sayisi}")
    for yuz in range(1, 7):
        yuz_sayisi = zar_sayaclari[yuz]
        oran = yuz_sayisi / atilis_sayisi
        print(oran)

zar_olasilik_simulasyonu(3600000)