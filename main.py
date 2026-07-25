# # 1-topshiriq
# talaba = {
#     'ism': 'Ali', 
#     'familiya': 'Valiyev', 
#     'yosh': 18, 
#     'guruh': '22-14'
#     }
# print(f"Ism: {talaba['ism']}, Guruhi: {talaba['guruh']}")

# # 2-topshiriq
# kitob = {
#     'nomi': 'Otkan kunlar', 
#     'muallifi': 'Abdulla Qodiriy', 
#     'nashr yili': '1926-yil', 
#     'sahifalar_soni': 384
#     }
# for key, value in kitob.items():
#     print(f"{key}: {value}")

# # 3-topshiriq
# telefon_modellari = {
#         'Shovkat': 'Iphone 13', 
#         'Dilshod': 'Samsung A16', 
#         'Ali': 'Samsung S25 Ultra', 
#         'Vali': 'Iphone 11', 
#         'Behruz': 'Pixel 9'
#     }
# for qiymat in telefon_modellari.values():
#     print(qiymat)

# # 4-topshiriq
# bozorlik = {'olma': 10000, 'non': 4000, 'sut': 12000}
# summ = sum(bozorlik.values())
# print(summ)

# # 5-topshiriq
# chorak_baholar = {'matematika': 5, 'fizika': 4, 'ingliz': 5}
# ortacha_baho = sum(chorak_baholar.values()) / len(chorak_baholar)
# print(ortacha_baho)

# # 6-topshiriq 
# tarjimon = {
#         'book': 'kitob', 
#         'pen': 'qalam', 
#         'water': 'suv', 
#         'pencil': 'ruchka', 
#         'watermelon': 'tarvuz'
#     }
# user = input("Bitta so'z kiriting: ")
# if user in tarjimon:
#     print(tarjimon[user])
# else:
#     print("So'z topilmadi")

# # 7-topshiriq
# ombor = {'qalam': 5, 'daftar': 40, 'ruchka': 8}
# for key, value in ombor.items():
#     if value < 10:
#         print(key, "kam qolgan")

# # 8-topshiriq 
# maosh = {'Alisher': 4500000, 'Nodira': 6200000}
# maksimum = max(maosh, key=maosh.get)
# print("Eng ko'p maosh:", maksimum, maosh[maksimum])

# # 9-topshiriq
# kitoblar = {'Sarob': True, 'Ufq': False}
# for nomi, qiymat in kitoblar.items():
#     if qiymat == True:
#         print("Mavjud:", nomi)

# # 10-topshiriq
# talabalar = {'Aziz': 21, 'Kamola': 17}
# for ism, kun in talabalar.items():
#     if kun < 20:
#         print(f"Ogohlantirish: {ism} ({kun} kun)")

# # 11-topshiriq
# musobaqa = {'Yulduz': 45, 'Barqaror': 52}
# golib = max(musobaqa, key=musobaqa.get)
# print("G'olib:", golib, musobaqa[golib], "ball")

# # 12-topshiriq
# haroratlar = {'Toshkent': 34, 'Nukus': 39, 'Buxoro': 37}
# eng_issiq = max(haroratlar, key=haroratlar.get)
# print(f"Eng issiq: {eng_issiq} ({haroratlar[eng_issiq]})")

# # 13-topshiriq
# mijozlar = {'Jasur': 150000, 'Malika': -25000}
# for ism, balans in mijozlar.items():
#     if balans < 0:
#         print("Qarzdor:", ism, balans)

# # 14-topshiriq
# menyular = {'lagmon': 35000, 'osh': 70000}
# for taom, narx in menyular.items():
#     if narx < 50000:
#         print("Byudjetli:", taom)

# # 15-topshiriq
# moshinabozor = {'Cobalt': 135000000, 'Damas': 95000000}
# eng_arzon = min(moshinabozor, key=moshinabozor.get)
# print("Eng arzon:", eng_arzon, "—", moshinabozor[eng_arzon])

# # 16-topshiriq
# kassa = {'Avatar': 45000, 'Dune': 38000}
# jami = sum(kassa.values())
# print("Jami daromad:", jami, "so'm")

# # 17-topshiriq
# blogerlar = {'ali_blog': 1200000, 'dilnoza_tv': 450000}
# for bloger, obunachilar in blogerlar.items():
#     if obunachilar > 1000000:
#         print("Mashhur:", bloger)

# # 18-topshiriq
# sayohat = {'Parij': 4, 'Rim': 3, 'Praga': 2}
# jami = sum(sayohat.values())
# print("Jami:", jami, "kun")

# # 19-topshiriq
# dorilar = {'Paracetamol': 0, 'Aspirin': 30}
# for dori, soni in dorilar.items():
#     if soni == 0:
#         print("Yetkazib berish:", dori)

# # 20-topshiriq
# xonalar = {101: True, 102: False, 103: False}
# for xona, band in xonalar.items():
#     if band == False:
#         print("Bo'sh xona:", xona)

# # 21-topshiriq
# emaillar = {'Sardor': 'sardor@firma.uz'}
# ism = input("Ismni kiriting: ")
# if ism in emaillar:
#     print(emaillar[ism])
# else:
#     print("Topilmadi")

# # 22-topshiriq
# buyurtmalar = {1005: 'Chilonzor, 12-uy'}
# raqam = int(input("Buyurtma raqami: "))
# if raqam in buyurtmalar:
#     print(buyurtmalar[raqam])
# else:
#     print("Manzil topilmadi")

# # 23-topshiriq
# qadamlar = {'Dushanba': 8200, 'Seshanba': 11500}
# eng_faol = max(qadamlar, key=qadamlar.get)
# print("Eng faol kun:", eng_faol)

# # 24-topshiriq
# savat = {'futbolka': 2, 'shim': 1, 'krossovka': 1}
# jami = sum(savat.values())
# print("Jami:", jami, "dona")

# # 25-topshiriq
# xodimlar = {'Aziza': 'Marketing', 'Bekzod': 'IT'}
# soni = 0
# for bolim in xodimlar.values():
#     if bolim == 'Marketing':
#         soni = soni + 1
# print("Marketingda:", soni, "xodim")

# # 26-topshiriq
# qoshiqlar = {'Yorqin kun': 185, 'Sokin tun': 240}
# eng_uzun = max(qoshiqlar, key=qoshiqlar.get)
# sekund = qoshiqlar[eng_uzun]
# daqiqa = sekund // 60
# qolgan_sekund = sekund % 60
# print("Eng uzun:", eng_uzun, "—", daqiqa, ":", qolgan_sekund)

# # 27-topshiriq
# natijalar = {'Laylo': 18, 'Otabek': 12}
# for ism, ball in natijalar.items():
#     if ball > 15:
#         print("A'lochi:", ism)

# # 28-topshiriq
# bekat_masofalari = {'Chorsu': 1.2, 'Beruniy': 0.6}
# eng_yaqin = min(bekat_masofalari, key=bekat_masofalari.get)
# print("Eng yaqin:", eng_yaqin, bekat_masofalari[eng_yaqin], "km")

# # 29-topshiriq
# hayvonlar = {'Zarina': 'mushuk', 'Jamshid': 'it'}
# for ism, tur in hayvonlar.items():
#     if tur == 'mushuk':
#         print("Mushuk egasi:", ism)

# # 30-topshiriq
# savdo = {'Yanvar': 12000000, 'Dekabr': 21000000}
# eng_yuqori = max(savdo, key=savdo.get)
# print("Eng yuqori:", eng_yuqori)

# # 31-topshiriq
# guruhlar = {'21-19': 24, '21-20': 22}
# jami = sum(guruhlar.values())
# print("Jami:", jami, "talaba")

# # 32-topshiriq
# benzin = {'Toshkent': 9800, 'Andijon': 9500}
# eng_arzon = min(benzin, key=benzin.get)
# print("Eng arzon:", eng_arzon)

# # 33-topshiriq
# darslar = {'1-dars': 25, '2-dars': 32}
# jami = sum(darslar.values())
# print("Jami:", jami, "daqiqa")

# # 34-topshiriq
# reyslar = {'HY123': 'Istanbul', 'HY456': 'Moskva'}
# reys = input("Reys raqami: ")
# if reys in reyslar:
#     print(reyslar[reys])
# else:
#     print("Reys topilmadi")

# # 35-topshiriq
# kartalar = {'4521': 'Botir Yusupov'}
# kod = input("Karta raqami (oxirgi 4 ta): ")
# if kod in kartalar:
#     print(kartalar[kod])
# else:
#     print("Noma'lum karta")

# # 36-topshiriq
# hosil = {'bugdoy': 120, 'paxta': 95}
# eng_kop = max(hosil, key=hosil.get)
# print("Eng ko'p:", eng_kop, hosil[eng_kop], "tonna")

# # 37-topshiriq
# olchamlar = {'S': 0, 'M': 12, 'L': 0}
# for olcham, soni in olchamlar.items():
#     if soni == 0:
#         print("Tugagan o'lcham:", olcham)

# # 38-topshiriq
# oqituvchilar = {'Matematika': 'Nilufar opa'}
# fan = input("Fan nomi: ")
# if fan in oqituvchilar:
#     print(oqituvchilar[fan])
# else:
#     print("O'qituvchi topilmadi")

# # 39-topshiriq
# chegirmalar = {'kurtka': 30, 'shim': 15}
# for mahsulot, foiz in chegirmalar.items():
#     if foiz > 20:
#         print("Katta chegirma:", mahsulot, foiz, "%")

# # 40-topshiriq
# dostlar = {'Shoxrux': 2003, 'Kamron': 2006}
# eng_yosh = max(dostlar, key=dostlar.get)
# print("Eng yosh:", eng_yosh, dostlar[eng_yosh])