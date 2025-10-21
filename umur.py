import datetime as waktu

print(f"=" *10 + "DATA" + "=" *10)

while True:   
    nama = input("\nMasukan nama \t\t: ")
    dnama = nama.isdigit() 
    if dnama == True:        
         print("Nama suspect harus berupa huruf!")
    else:
        break
while True:
    tanggal = input("Masukan tanggal lahir \t: ")
    dtanggal = tanggal.isdecimal()
    if dtanggal == False:
        print("Tanggal lahir harus berupa angka!")
    else:
        tanggal = int(tanggal)
        break
while True:
    bulan = input("Masukan bulan lahir \t: ")
    dbulan = bulan.isdecimal()
    if dbulan == False:
        print("Bulan lahir harus berupa angka!")
    else:
       bulan = int(bulan)
       break
while True:
     tahun = input("Masukan tahun lahir \t: ")
     dtahun = tahun.isdecimal()
     if dtahun == False:
         print("Tahun lahir harus berupa angka!")
     else:
         tahun = int(tahun)
         break
print(f"\n" + "=" * 10 + "OUTPUT" + "=" *10 +"\n")
print(f"Nama \t\t: {nama}\nTanggal \t: {tanggal}\nBulan \t\t: {bulan}\nTahun \t\t: {tahun}")
hariini = waktu.date.today()
lahir = waktu.date(tahun,bulan,tanggal)
day = hariini - lahir
umur = day.days // 365
sisabulan = (day.days % 365) // 30
print(f"Umur \t\t: {umur} tahun,{sisabulan} bulan\nTelah hidup \t: {day.days:,} day")