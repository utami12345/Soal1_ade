angka = 0
genap = 0
ganjil = 0
total = 0
ulang = "y"
while ulang == "y":
    angka = int(input("Masukkan angka anda:"))
    if angka > 0:
        print("Bilangan yang anda input adalah bilangan positf")
    else:
        print("Bilangan yang anda input adalah bilangan negatif")
    if angka % 2 == 0:
        print("Bilangan yang anda input adalah bilangan genap")
        genap += 1 
    else:
        print("Bilangan yang anda input adalah bilangan ganjil")
        ganjil += 1
    ulang = (input("Apakah anda ingin input ulang? (y/n)"))
    if ulang != "y":
        break

total = ganjil + genap

print("Ade Syahlan's Results")
print(f"Total angka yang anda input adalah {total}")
print(f"Total bilangan genap {genap}")
print(f"Total bilangan ganjil {ganjil}")