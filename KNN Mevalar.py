# Pythonda K-NN algoritmi
from sklearn.neighbors import KNeighborsClassifier
import numpy as np

# 🔹 O'quv (training) ma'lumotlar
# Har bir qator: [vazn, diametr]
X_train = [
    "telefonni iwga tushirganimda sms keganidi imei qiling deb lekin sotuvchi bln boglandim bular belgilangan muddatgacha kompaniya tomonidan qilinar ekan.Maxsulot va yaxwi xizmat uchun rahmat",    # Olma
    "telefon yaxshi, yetkazib berishiga gap yo'q",
    "narxi hamyonbop, ishlatishga qulay",
    "play Market ochib bo'lmadi",
    "Zaryadi uncha kupga bormaydi 2 soatga yetadi imeika surayabdi imeika muammo"
    "Imeidan o'tmagan ekan"# Olma
     # Gilos
]

# Har bir meva turi (0 = Olma, 1 = Mandarin, 2=Gilos)
y_train = [0, 0, 0, 1, 1, 1]

# 🔹 K-NN model
model = KNeighborsClassifier(n_neighbors=3)  # K=3
model.fit(X_train, y_train)

# 🔹 Yangi meva (sinov ma'lumoti)
yangi_izoh = "Telefon yaxshi hamyonboq va qulay"

# Natijani aniqlaymiz
natija = model.predict(yangi_izoh)
if natija[0] == 0:
    print("Ijobiy")
if natija[0]==1:
    print("Salbiy")



