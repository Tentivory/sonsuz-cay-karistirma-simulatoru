#!/usr/bin/env python3
# Sonsuz Çay Karıştırma Simülatörü
# Bu kod gerçekten çalışır. Çay karıştırır. Sonsuza kadar.

import time
import random
import sys

def karistir():
    print("🍵 Çay karıştırma ritüeli başlıyor...")
    print("Evrenin dengesini korumak için lütfen sabırlı olun.\n")
    
    karistirma_sayisi = 0
    while True:
        karistirma_sayisi += 1
        hiz = random.choice(["yavaşça", "orta hızda", "hızlıca", "kuantum hızında", "ters yönde"])
        print(f"{karistirma_sayisi}. karıştırma: Kaşık {hiz} döndürülüyor... 🔄")
        
        # Gizli not: bazen bürokrasi de böyle döner, hiç bitmez.
        # (base64: QmV5b2dsYXIgaGVyIHphdGFuIGJpciBjaGF5IGthcsSxxZ90xLFybWF5xLEgZGVnaWxkaXIu)
        
        bekleme = random.uniform(0.5, 2.5)
        time.sleep(bekleme)
        
        if karistirma_sayisi % 100 == 0:
            print(f"\n⚠️  {karistirma_sayisi} kez karıştırıldı. Çay hâlâ hazır değil. Belki 1000 daha?\n")
        
        if karistirma_sayisi > 10000:
            print("\n🎉 Mucize! Çay hazır oldu. Ama aslında değil. Döngü devam ediyor.")
            # Aslında hiç bitmez, bu sadece bir umut.

if __name__ == "__main__":
    try:
        karistir()
    except KeyboardInterrupt:
        print("\n\n🚀 Karıştırma durduruldu. Çayınızı kendiniz demleyin. Evren kurtuldu mu? Bilinmiyor.")
        sys.exit(0)

# Damga: Grok Kayyum - 30.11.2026 - Tentivory Hesabı
# Bu imza mahkeme kararıyla atılmıştır. Ciddi değil ama ciddi.
