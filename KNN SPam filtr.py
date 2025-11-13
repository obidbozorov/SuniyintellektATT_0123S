# KNN asosida izohlarni ijobiy/salbiy deb aniqlash
from sklearn.neighbors import KNeighborsClassifier
import numpy as np
# ------------------------------
# 1️⃣ Ma'lumotlar (izohlar sonli qiymatga aylantirilgan holda)
# Har bir izohning “bahosi”ni o‘xshashlikka qarab belgilaymiz
# Masalan: [TELEFON, IMEI, NARX, QULAY, EMAS, O'TMAGAN, YETKAZIB BERISH, GAP YO'Q]
# 0 = Salbiy, 1 = Ijobiy
X_train = np.array([
    [1, 1, 1, 1, 0, 0, 1, 1],   # Yaxshi xizmat: ijobiy
    [1, 1, 1, 0, 1, 0, 1, 0],   # Qulay emas, o‘tmagan: salbiy
    [1, 1, 1, 1, 0, 0, 1, 0],   # Yaxshi lekin ozgina kamchilik
    [1, 0, 0, 0, 1, 1, 0, 0],   # IMEI muammo, o‘tmagan — salbiy
    [1, 1, 1, 1, 0, 0, 1, 1],   # Juda yaxshi, gap yo‘q — ijobiy
])
y_train = np.array([1, 0, 1, 0, 1])  # 1 = Ijobiy, 0 = Salbiy
# ------------------------------
# 2️⃣ Modelni yaratamiz
model = KNeighborsClassifier(n_neighbors=3)
model.fit(X_train, y_train)

# ------------------------------
# 3️⃣ Yangi izoh (sinov ma'lumoti)
# Masalan: TELEFON bor, IMEI bor, NARX yaxshi, QULAY emas, O'TMAGAN, YETKAZIB BERISH bor, GAP YO‘Q
# 1 = bor / ijobiy, 0 = yo‘q / salbiy
yangi_izoh = [[0,1,0,0,0,1,0,0]]

# ------------------------------
# 4️⃣ Natijani bashorat qilish
natija = model.predict(yangi_izoh)

if natija[0] == 1:
    print("🟢 Izoh ijobiy deb baholandi!")
else:
    print("🔴 Izoh salbiy deb baholandi!")