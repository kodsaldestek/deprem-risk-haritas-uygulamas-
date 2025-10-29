import pandas as pd

# 81 il listesi
iller = [
    "Adana","Adıyaman","Afyonkarahisar","Ağrı","Aksaray","Amasya","Ankara","Antalya",
    "Ardahan","Artvin","Aydın","Balıkesir","Bartın","Batman","Bayburt","Bilecik",
    "Bingöl","Bitlis","Bolu","Burdur","Bursa","Çanakkale","Çankırı","Çorum","Denizli",
    "Diyarbakır","Düzce","Edirne","Elazığ","Erzincan","Erzurum","Eskişehir","Gaziantep",
    "Giresun","Gümüşhane","Hakkari","Hatay","Iğdır","Isparta","İstanbul","İzmir",
    "Kahramanmaraş","Karabük","Karaman","Kars","Kastamonu","Kayseri","Kırıkkale","Kırklareli",
    "Kırşehir","Kilis","Kocaeli","Konya","Kütahya","Malatya","Manisa","Mardin","Mersin",
    "Muğla","Muş","Nevşehir","Niğde","Ordu","Osmaniye","Rize","Sakarya","Samsun","Siirt",
    "Sinop","Sivas","Şanlıurfa","Şırnak","Tekirdağ","Tokat","Trabzon","Tunceli","Uşak",
    "Van","Yalova","Yozgat","Zonguldak"
]

# Bölgeler
bolge_listesi = ["Marmara","Ege","İç Anadolu","Akdeniz","Doğu Anadolu","Karadeniz"]

# Risk sözlüğü (1-5 arası, gerçekçi tahmini)
risk_dict = {
    "Adana": 4, "Adıyaman": 5, "Afyonkarahisar": 3, "Ağrı": 5, "Aksaray": 2, "Amasya": 4,
    "Ankara": 3, "Antalya": 3, "Ardahan": 4, "Artvin": 2, "Aydın": 3, "Balıkesir": 4,
    "Bartın": 2, "Batman": 5, "Bayburt": 4, "Bilecik": 4, "Bingöl": 5, "Bitlis": 5,
    "Bolu": 4, "Burdur": 3, "Bursa": 4, "Çanakkale": 4, "Çankırı": 4, "Çorum": 3,
    "Denizli": 3, "Diyarbakır": 5, "Düzce": 5, "Edirne": 2, "Elazığ": 5, "Erzincan": 5,
    "Erzurum": 4, "Eskişehir": 3, "Gaziantep": 4, "Giresun": 2, "Gümüşhane": 3, "Hakkari": 5,
    "Hatay": 5, "Iğdır": 5, "Isparta": 3, "İstanbul": 4, "İzmir": 4, "Kahramanmaraş": 5,
    "Karabük": 4, "Karaman": 2, "Kars": 4, "Kastamonu": 4, "Kayseri": 3, "Kırıkkale": 3,
    "Kırklareli": 2, "Kırşehir": 3, "Kilis": 4, "Kocaeli": 5, "Konya": 2, "Kütahya": 3,
    "Malatya": 5, "Manisa": 3, "Mardin": 5, "Mersin": 3, "Muğla": 2, "Muş": 5,
    "Nevşehir": 2, "Niğde": 2, "Ordu": 2, "Osmaniye": 4, "Rize": 2, "Sakarya": 5,
    "Samsun": 3, "Siirt": 5, "Sinop": 2, "Sivas": 3, "Şanlıurfa": 5, "Şırnak": 5,
    "Tekirdağ": 3, "Tokat": 3, "Trabzon": 2, "Tunceli": 5, "Uşak": 3, "Van": 5,
    "Yalova": 4, "Yozgat": 2, "Zonguldak": 3
}

# Veri oluştur
data = {
    "il": iller,
    "bolge": [bolge_listesi[i%6] for i in range(len(iller))],
    "risk_seviyesi": [risk_dict[il] for il in iller]
}

df = pd.DataFrame(data)
df.to_csv("deprem_risk.csv", index=False)

print("deprem_risk.csv dosyası oluşturuldu!")
