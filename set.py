nomor = {1, 2, 3, 4, 2, 3, 5}
print(f"Set nomor (tidak berurutan): {nomor}")

# tampilkan terurut
print(f"Set nomor (terurut): {sorted(nomor)}")  # sorted mengembalikan list

nomor.add(6)
print(f"Setelah ditambah (terurut): {sorted(nomor)}")

print(f"Apakah 3 ada di set? {3 in nomor}")
print(f"Apakah 10 ada di set? {10 in nomor}")
