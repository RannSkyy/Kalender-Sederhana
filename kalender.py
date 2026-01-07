print ('''
    |=======================|
    |   Program Kalender    |
    |=======================|
''')

import calendar

tahun = int(input("Masukan Tahun: "))
bulan = int(input("Masukan Bulan: "))
print()

print("Hasil")

print(calendar.month(tahun, bulan))