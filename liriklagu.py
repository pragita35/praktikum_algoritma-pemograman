import sys
import time

def jalanin_lirik():
    lirik = [
        ("Aku yang jatuh cinta", 0.10),
        ("Haruskah kau beri aku kesempatan", 0.07),
        ("Ingin aku jadi kekasih yang baik", 0.07),
        ("Berikan aku kesempatan oh", 0.08),
        ("Taukah dirimu?, taukah hatimu?", 0.06),
        ("Berulang kuketuk, aku mencintamu", 0.08),
        ("Tapi dirimu tak pernah sadari", 0.05),
        ("Aku yang jatuh cinta", 0.10),
    ]

    delay = [7.2, 3, 2.5, 7.5, 3.5, 4, 3.5, 3.5]

    print("\nAku yang jatuh cinta - Dudy Oris==")
    time.sleep(2)

    for i, (baris_lagu, delay_karakter) in enumerate(lirik):
        for karakter in baris_lagu:
            print(karakter, end='')
            sys.stdout.flush()
            time.sleep(delay_karakter)  # <== ini harus masuk ke dalam for karakter
        time.sleep(delay[i])           # <== ini harus di luar for karakter, tapi tetap di dalam for i
        print('')                      # pindah baris

print("// code by agit")

jalanin_lirik()
