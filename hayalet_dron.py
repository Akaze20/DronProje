import time
import json
import random

# --- BAŞLANGIÇ AYARLARI ---
# Belgrad Ormanı civarı koordinatları
lat = 41.1790
lon = 28.9650
alt = 50  # 50 metre yükseklik

print("👻 Hayalet Dron Simülasyonu Başlatıldı!")
print("🌲 Konum: Belgrad Ormanı üzerinde sanal uçuş başlıyor...")


def yapay_zeka_simulasyonu():
    """
    %15 ihtimalle bozuk yol veya heyelan tespiti yapar.
    """
    olasiliklar = ["Temiz"] * 8 + ["Çökme", "Heyelan"]
    return random.choice(olasiliklar)


try:
    while True:
        # 1. HAREKET SİMÜLASYONU
        # Dronu kuzey-doğu yönüne doğru yavaşça hareket ettiriyoruz
        lat += 0.00015  # Yaklaşık 15 metre kuzeye
        lon += random.uniform(-0.0001, 0.0002)  # Hafif sağ sol yaparak git

        # Yükseklik biraz değişsin (Rüzgar etkisi vs.)
        alt += random.uniform(-1, 1)

        # 2. YAPAY ZEKA TESPİTİ
        durum = yapay_zeka_simulasyonu()
        tespit_verisi = None

        if durum in ["Çökme", "Heyelan"]:
            tespit_verisi = durum
            print(f"🚨 TESPİT YAPILDI: {durum}")

        print(f"📍 Uçuluyor... Lat: {lat:.5f}, Lon: {lon:.5f}, Alt: {alt:.1f}m")

        # 3. VERİYİ KAYDET (Harita sunucusu okusun diye)
        yeni_veri = {
            "lat": lat,
            "lon": lon,
            "alt": alt,
            "tespit": tespit_verisi
        }

        # Dosya okuma/yazma işlemi
        try:
            # Önce eski veriyi oku
            with open('veri.json', 'r') as f:
                data_list = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            data_list = []

        data_list.append(yeni_veri)

        # Dosya çok şişmesin, son 500 veriyi tut
        if len(data_list) > 500:
            data_list = data_list[-500:]

        # Güncel veriyi yaz
        with open('veri.json', 'w') as f:
            json.dump(data_list, f)

        # 1 saniye bekle (Gerçek zamanlı hissi için)
        time.sleep(1)

except KeyboardInterrupt:
    print("\n🛑 Simülasyon durduruldu.")