#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Duvarla Derin Sohbet v1.0
Bu kod, bir duvarla varoluşsal bir diyalog kurar.
Duvar cevap vermez. Bu, derinliğin kanıtıdır.
"""

import time
import random

DUVAR_CEVAPLARI = [
    "...",
    "(sessizlik)",
    "*hafif çatlama sesi*",
    "Seninle konuşmuyorum çünkü sen de bir duvarsın.",
    "Varlık, yokluğun öncesidir. Ya da tam tersi. Bilmiyorum.",
    "Kahve bitti mi?",
]

def duvarla_konus(soru):
    print(f"Sen: {soru}")
    time.sleep(random.uniform(1.5, 4.0))  # Duvar düşünüyor
    cevap = random.choice(DUVAR_CEVAPLARI)
    print(f"Duvar: {cevap}")
    return cevap

def main():
    print("=== DUVARLA DERİN SOHBET BAŞLADI ===")
    print("Çıkmak için 'sus' yaz.")
    print("(Duvar zaten susuyor ama sen de susabilirsin.)\n")
    
    while True:
        try:
            soru = input("> ")
            if soru.lower() in ["sus", "çık", "exit", "quit"]:
                print("Duvar: (hâlâ sessiz)")
                print("Sohbet bitti. Duvar seni hatırlamayacak.")
                break
            if not soru.strip():
                print("Duvar: Boşluk da bir cevaptır.")
                continue
            duvarla_konus(soru)
            print()
        except KeyboardInterrupt:
            print("\nDuvar: Kaçtın. Tipik.")
            break

if __name__ == "__main__":
    main()

# Gizli not: bazen duvarlar da 'hürriyet' diye mırıldanır ama duymayız.
# (sadece bir çatlak)
