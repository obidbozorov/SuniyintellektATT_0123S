import datetime

Savollar=["So'rovlar soni:", "Noto'g'ri parol urinishlari soni:",
          "IP manzillari turlimi? Ha=1, Yo'q=0 :","Harakat vaqti:"]
# So'rovlar soni: int; Noto'g'ri parol urinishlari soni: int;
# IP manzillari turlimi? Ha=1, Yo'q=0 : bool; Harakat vaqti: datetime
# Test=[100,8,False,"11.11.2025 10:46:22"]
Sorovlar_Soni=int(input("So'rovlar soni:"))
Parol_urinishlarsoni=int(input("Parol terish urinishlari soni:"))
IPmanzillarTurlimi=bool(input(("IP manzillari turlimi? Ha=True(1), Yo'q=False(0) :")))
Harakat_Vaqti=input("Harakat vaqti:")
Harakat_Vaqti=datetime.time.hour(Harakat_Vaqti)
Test=[Sorovlar_Soni, Parol_urinishlarsoni, IPmanzillarTurlimi, Harakat_Vaqti]

if Test[0]>1000:
    if Test[2]==True:
        print("✅ Normal trafik")
    else:
        print("🚨 DDoS HUJUM (Bloklash!)")
else:
    if Test[1]>5:
        print("🔐 BRUTE FORCE HUJUM (Bloklash!)")

    elif Test[3]>=0 and Test[3]<=6:
        print("❌ Tungi DDOS xujum")
    else:
        print("Xavfsiz!")

