# # a=int(input("havo haroratini kirgizing: "))
# # if a<0:
# #     print("Sovuq, qalin kiyining")
# # elif a<20:
# #     print("salqin")
# # elif a>20:
# #     print("issiq")
# # a = int(input("havo haroratini kirgizing: "));
# # print("Sovuq, qalin kiyining") if a < 0 else print("salqin") if a < 20 else print("issiq")

# # tarif=input("tarif kiriting:")
# # km=int(input("necha km yetkazilishi:"))
# # if tarif=="oddiy":
# #     if km<=5:543843484
# #         narx=10000
# #     else:
# #         narx=10000+(km-5)*1000
# # if tarif=="tezkor":
# #     if km<=5:
# #         narx=15000
# #     else:
# #         narx=15000+(km-5)*1500

# # if tarif=="ultra":
# #     if km<=5:
# #         narx=20000
    #  else:
# #         narx=20000+(km-5)*2000
#  print(narx)

# minut=int(input("necha minut turdingiz"))
# if minut<=0:
#     narx=0
# elif minut<=60:
#     narx=3000
# else:
#     narx=13000+(minut-360)//30*50
# print(narx,"so'm")
# s=("alibek","olimjon","temurbek");
# s=list(s);s.append("shoxrux")
# s=tuple(s)
# print(s)

# karta={"ism":"Olimjon","yosh":"15","shahar":"amudaryo"}
# user = {"ism":"olimjon","yosh":"15"}
# print(user.get("telefon","yo'q"))
# karta["yosh"]=16
# karta["maktab"]="10"
# print(karta)
# print(len(karta))
# d = {"a": 1, "b": 2}
# d["a"] = 10
# d["c"] = 3
# print(d)
# print(len(d))

# texts = {"uz": "Salom", "ru": "Привет", "en": "Hello"}
# til=input("tilni kirgizing:")
# print(texts.get(til,"til topilmadi"))
# user = {"name": "Ali", "age": 15}
# print(user["name"])

# sozlar = {"book": "kitob", "car": "mashina", "apple": "olma"}
# soz=input("sozni kirgizing:")
# print(sozlar.get(soz,"til topilmadi"))

# narx = {"non": 4000, "sut": 12000, "tuxum": 1500}
# nom = input("Mahsulot nomi: ")
# soni = int(input("Soni: "))
# if nom in narx:
#     print("Jami:", narx[nom] * soni, "so'm")
# else:
#     print("Bunday mahsulot yo'q")

# def bola(a,b):
#     try:
#         natija = a/b
#     except ZeroDivisionError:
#         return "Xato: 0 ga bo'lib bo'lmaydi!"
#     except TypeError:
#         return "Xato: sonlar kerak."
#     else:
#         return natija
#     finally:
#         print("hisob tugadi")
# print(bola(10,2))
# print(bola(10,0))
# print(bola(10,"2"))

# def foydalanuvchini_tekshir(ism,yosh,parol):
#     def yosh_tekshir(yosh):
#         if yosh<18:
#             return "Xatolik voyaga yetmagan"
#     def parol_tekshir(parol):
#         if len(parol)<6:
#             return "Xatolik:Paraol juda qisqa"
#     xato=yosh_tekshir(yosh)
#     if xato:
#         return xato
#     xato=parol_tekshir(parol)
#     if xato:
#         return xato
#     return f"Tabriklaymiz! siz ro'yxatdan otdinggiz"
# print(foydalanuvchini_tekshir("rara",14,"farachka"))

# def teskari_ism(ism,ism1):
#     return ism,ism1[::-1]
# print(teskari_ism("olimjon","doston"))

# def tashqi_funksiya():
#     print("tashqi funksiya ishladi")
#     def ichki_funksiya():
#         print("ichki funksiya ishladi")
#     ichki_funksiya()
# tashqi_funksiya()

# def teskari_qil(son):
#     return int(str(son)[::-1])
# def tashqi(vaqtincha):
#     def draja_hisobla(son):
#         return vaqtincha(son)**2
#     return draja_hisobla
# natija=tashqi(teskari_qil)
# print(natija(25))
#
# class SHAXS:
#     def __init__(self,ism,familia):
#         self.ism = ism
#         self.familia = familia
# shaxs1=SHAXS("olimjon","doston")
# print(shaxs1.ism,shaxs1.familia)
# # init-class atributlarini elon qiluvchi funksiya

# class Mashina:
#     def __init__(self,rang,model):
#         self.rang = rang
#         self.model = model
#         self.tezlik=0
#     def yurish(self,km):
#         self.tezlik=km
#         print(f"{self.model}:{km}km/soat")
# m=Mashina("qora","Malibu 2 turbo")
# m.yurish(300)

# class Shaxs:
#     def __init__(self,ism,fam):
#         self.ism = ism
#         self.fam = fam
#     def metod1(self):
#         return f'{self.ism} {self.fam}'.upper()
#     def metod2(self,maktab):
#         return f'{self.ism} {self.fam} {maktab}-maktab oquvchisi'
#     def metod3(self,boy):
#
#         return (f'{self.ism} {self.fam}-ning boyi {boy}-cm')
# shaxs1=Shaxs("Dostonbek","Chotbayev")
# print(shaxs1.metod3("182"))
#
# class Maktab:
#     def __init__(self,maktab):
#         self.maktab = maktab
#     def metod1(self,sinf):
#         return f'{self.maktab} {sinf}'
#     def metod2(self,oquvchi):
#         return f'{self.maktab} {oquvchi}'
#     def metod3(self,fan):
#         return f'{self.maktab} {fan}'

# ism="Olimjon"
# fam="Ismoilov"
# print(ism,     fam,"mentor bo'lib ishlaydi")
# print(ism+" "+fam+" mentor bo'lib ishlaydi")
# print(f"{ism}     {fam} mentor bo'lib ishlaydi")

# class Sinf():
#     def __init__(self,sinf,sinf2,fio):
#         self.sinf=sinf
#         self.klasi=sinf2
#         self.fio=fio
#     def umumiy(self):
#         return  (f"{self.sinf} {self.klasi}-sinf o'quvchisi"
#                  f" {self.fio} imtihon topshirdi")
#     def alohida(self):
#         return (f"{self.sinf} {self.klasi}-sinf o'quvchisi"
#                 f" {self.fio} imtihon topshirmadi Yiqildi!!!!😁😁😁")
# oquv1=Sinf("9","b","Diana Sardorbekova")
# oquv2=Sinf("9","a","Temur Sobirboyev")
# print(oquv1.alohida())
# print(oquv2.umumiy())

# class Date():
#     def __init__(self,ism,fam,tkun):
#         self.ism = ism
#         self.fam = fam
#         self.tkun = tkun
#     def umumiy(self):
#         return f"{self.ism} {self.fam} {self.tkun}-da tugilga"
#     def alohida(self):
#         return (f"ism:{self.ism}"
#                 f"fam:{self.fam}"
#                 f"tugilga sana:{self.tkun}")
# oquv1=Date("Olimjon","Ismoilov","04.07.2011")
# oquv2=Date("Olimjon","Ismoilov","04.07.2011")
# print(oquv1.alohida())
# print(oquv2.umumiy())

# class Oquvchi():
#     sanash=0
#     def __init__(self,fio,sinf):
#         self.fio = fio
#         self.sinf = sinf
#         Oquvchi.sanash+=1
#     def umumiy(self):
#         return f"{self.fio} {self.sinf}-oquvchi"
#     @classmethod
#     def obyektlar_soni(cls):
#         return f"Klassdan yaratilgan obyektlar soni:{Oquvchi.sanash}"
# fio1=Oquvchi("Diana Sardarbekova",9)
# fio2=Oquvchi("Temur Sobirboyev",9)
# print(Oquvchi.obyektlar_soni())

# class OQUVCHI:
#     soni = 0
#     def __init__(self, fio, sinf):
#         self.fio = fio
#         self.sinf = sinf
#         OQUVCHI.soni += 1
#     @classmethod
#     def obyeklar_soni(cls):
#         return cls.soni
#     @classmethod
#     def yangi(cls, fio):
#         return cls(fio, 9)
#     @staticmethod
#     def salom():
#         print("Salom!")
#     @staticmethod
#     def yigindi(a, b):
#         return a + b
# fio1 = OQUVCHI("Diana Sardarbekova", 9)
# fio2 = OQUVCHI.yangi("Temur Sobirboyev")
# print(OQUVCHI.obyeklar_soni())
# OQUVCHI.salom()
# print(OQUVCHI.yigindi(2, 3))
# fio3=OQUVCHI.yangi("Ali Valiyev")
# print((fio3.fio, fio3.sinf))
#
# class ACCOUNT:
#     def __init__(self,login, parol,yil):
#         self._login = login  #Protected Maxsus darajada ochiq
#         self.__parol = parol  #pirvate maxfiy
#         self.yil = yil   #public ochiq
#     def parolni_korish(self):
#         return f"{self.__parol}"
#     def parolni_almashtirish(self,old,new):
#         if old==self.__parol:
#             self.__parol=old
#             return "Parolni almashtirish"
#         else:
#             return "parol xato"
#     def loginni_korish(self):
#         return f"{self._login}"
#     def loginni_almashtirish(self,old,new):
#         if old==self._login:
#             self._login=old
#             return "Loginni almashtirish"
#         else:
#             return "login xato"
#     def yilni_korish(self):
#         return self.yil
#     def yilni_almashtirish(self,old,new):
#         if old==self.yil:
#             self.yil=new
#             return "Yilni almashtirish"
#         else:
#             return "yil xato"
# ac1=ACCOUNT("dostonbek","qwertyui",2027)
# print(ac1.parolni_almashtirish("qwertyui","1234"))
# print(ac1.loginni_almashtirish("dostonbek","1234"))
# print(ac1.yilni_almashtirish(2027,2026))
# print(ac1.parolni_korish())
# print(ac1.loginni_korish())
# print(ac1.yilni_korish())
#
# class ACCOUNT():
#     def __init__(self,ism,login,parol):
#         self.ism = ism
#         self._login = login
#         self._parol = parol
#     def umumiy(self):
#         return f"{self.ism} {self._login}"
#     @property #metodni hususiyatga aylantirish
#     def parol(self):
#         return "********"
#     @parol.setter
#     def parol(self,yangi):
#         if len(yangi)==8:
#             self._parol=yangi
#         else:
#             raise ValueError("parol qisqa")
#     @property
#     def login(self):
#         return "olimjon123"
#     @login.setter
#     def login(self,yangi):
#         if len(yangi)>=10:
#             self._login=yangi
#         else:
#             raise ValueError("loginda kamida 10 ta belgi")
#     @property
#     def ism(self):
#         return self._ism
#     @ism.setter
#     def ism(self, yangi):
#         if not yangi.strip():
#          raise ValueError("ism bosh bolmasligi kerak")
#         self._ism = yangi.capitalize()
# ac1=ACCOUNT("olimjon","qwertyui","12345678")
# print(ac1.ism)
# print(ac1.login)
# print(ac1.parol)

# class Animals():
#     def __init__(self,name):
#         self.name = name
#     def ovoz(self):
#         return f"{self.name} ovqatlanayabdi"
# class hurish(Animals):
#     def ovoz(self):
#         return f"{self.name} vow-vow dedi"
# class miyovlash(Animals):
#     def ovoz(self):
#         return f"{self.name} miyow dedi"
# m1=hurish+("sharik")
# m2=miyovlash("miko")
# print(m1.ovoz())
# print(m2.ovoz())

# class Maktab:
#     def __init__(self,ism,sinf):
#         self.ism = ism
#         self.sinf = sinf
# class Maktab2(Maktab):
#     def salom(self):
#         return f"{self.ism}-ismli o'quvchi,{self.sinf}-sinda o'qiydi "
# class Maktab3(Maktab):
#     def salom(self):
#         return f"{self.ism}-ismli o'quvchi,{self.sinf}-sinfda o'qiydi"
# m1 =Maktab2("Olimjon",9)
# m2 =Maktab3("Timur",8)
# print(m1.salom())
# print(m2.salom())

# class Qahramon():
#     def __init__(self,nomi):
#         self.nomi = nomi
#     def info(self):
#         return f"Qahramon:{self.nomi}"
# class batman(Qahramon):
#     def __init__(self,nomi):
#         super().__init__(nomi)
#     def iambetmen(self):
#         return "Men brus benner betmenman"
# class dushman(Qahramon):
#     def __init__(self,nomi):
#         super().__init__(nomi)
#         self.nomi=nomi
#     def info(self):
#         return "superman betman dushmani"
# b2=batman("Benner Betman")
# b3=dushman("super")
# print(b2.iambetmen())
# print(b3.info())
# print(b2.info())

# class Maktab:
#     def __init__(self,raqam):
#         self.raqam = raqam
# class Sinf(Maktab):
#     def __init__(self,raqam,sinf):
#         super().__init__(raqam)
#         self.sinf = sinf
# class Oquvchi(Sinf):
#     def __init__(self,raqam,sinf,fio):
#         super().__init__(raqam,sinf)
#         self.fio = fio
# class Bir:
#     pass
# class Ikki(Bir):
#     pass
# class Uch(Ikki):
#     pass
# class Tort(Uch):
#     pass
# m1=Oquvchi("10-sonli maktab","9-sinf","Olimjon Ismoilov")
# print(m1.fio)
# print(m1.raqam)
# print(m1.sinf)

# class Voris:
#     def __init__(self,ism):
#         self.ism = ism
#         self.ulish=0
# class Meros:
#     def __init__(self,jami_mulk,vorislar):
#         self.jami_mulk = jami_mulk
#         self.vorislar = vorislar
#     def teng_taqsimla(self):
#         if not self.vorislar:
#             return
#         har_biriga=self.jami_mulk/len(self.vorislar)
#         for i in self.vorislar:
#             i.ulish+=har_biriga
#     def hisobot(self):
#         print(f"jami mulk:{self.jami_mulk} som")
#         for i in self.vorislar:
#             print(f"{i.ism} oladi:{i.ulish} som")
# vorislar=[Voris("Diana"),Voris("Shohruh"),Voris("Alibek")]
# meros=Meros(jami_mulk=90_000_000,vorislar=vorislar)
# meros.teng_taqsimla()
# meros.hisobot()

# class Kino:
# #      def __init__(self,nom):
# #          self.nom=nom
# #      def info(self):
# #          return f"{self.nom} TV da bor"
# # class Supermen(Kino):
# #      def __init__(self,nom,turi):
# #          super().__init__(nom)
# #          self.turi=turi
# #      def info(self):
# #          return f"{self.nom} Kino! turi:{self.turi}"
# # class Rek(Kino):
# #      def info(self):
# #          return f"{self.nom} Kinodan keyin qoyiladi"
# # s=Supermen("Supermen","Superqahramonlik")
# # r=Rek("Reklama")
# # print(s.info())
# # print(r.info())

# class Animal:
#     def __init__(self, nom):
#         self.nom = nom
#     def info(self):
#         return f"{self.nom} zooparkda bor!"
# class Sher(Animal):
#     def __init__(self, nom, turi):
#         super().__init__(nom)
#         self.turi = turi
#     def info(self):
#         return f"{self.nom}   zooparkda bor! turi:{self.turi}"
# class panda(Animal):
#     def __init__(self, nom, ogirligi):
#         super().__init__(nom)
#         self.ogirligi = ogirligi
#     def info(self):
#         return f"zooparkda {self.nom}hayvon bor va ogirligi{self.ogirligi} "
# sh=Sher("Sher","Afrika")
# print(sh.info())

# class animal:
#     def __init__(self, nom):
#         self.nom = nom
#     def ovoz(self):
#         return f"{self.nom} ovoz chiqardi"
# class dog(animal):
#     def __init__(self, nom):
#         self.nom = nom
#     def ovoz(self):
#         return f"{self.nom} hurdi"
# class cat(animal):
#     def __init__(self, nom):
#         self.nom = nom
#     def ovoz(self):
#         return f"{self.nom} miyovladi"
# class horse(animal):
#     def __init__(self, nom):
#         self.nom=nom
#     def ovoz(self):
#         return f"{self.nom} kishnadi"
# class chikken(animal):
#     def __init__(self, nom):
#         self.nom=nom
#     def ovoz(self):
#         return f"{self.nom} qichqirdi"
# class cow(animal):
#     def __init__(self, nom):
#         self.nom=nom
#     def ovoz(self):
#         return f"{self.nom} muladi"
# d=cat("momiq")
# d2=dog("sharik")
# d3=horse("mustang")
# d4=chikken("xo'roz")
# d5=cow("mol")
# print(d.ovoz())
# print(d2.ovoz())
# print(d3.ovoz())
# print(d4.ovoz())
# print(d5.ovoz())

"""Maktab dars jadvali tuzuvchi (OOP + fayl)."""
import json
from pathlib import Path

KUNLAR = ["Dushanba", "Seshanba", "Chorshanba", "Payshanba", "Juma", "Shanba"]
BAZA = Path("jadval.json")    # dastur qayta o'qiydigan ma'lumotlar
HISOBOT = Path("jadval.txt")  # chop etish uchun matn


class Dars:
    def __init__(self, raqam, fan, oqituvchi, xona):
        self.raqam = raqam
        self.fan = fan
        self.oqituvchi = oqituvchi
        self.xona = xona

    def __str__(self):
        return f"{self.raqam}-dars: {self.fan} | {self.oqituvchi} | {self.xona}-xona"


class Sinf:
    def __init__(self, nom):
        self.nom = nom
        self.jadval = {kun: {} for kun in KUNLAR}  # kun -> {raqam: Dars}

    def kun_matni(self, kun):
        darslar = self.jadval[kun]
        qatorlar = [f"  {darslar[r]}" for r in sorted(darslar)]
        return "\n".join(qatorlar) or "  (dars yo'q)"

    def matn(self):
        kunlar = [f"{kun}:\n{self.kun_matni(kun)}" for kun in KUNLAR]
        return f"===== {self.nom} sinfi =====\n" + "\n".join(kunlar)


class JadvalTizimi:
    def __init__(self):
        self.sinflar = {}
        self.yuklash()

    def qoshish(self, nom, kun, dars):
        # sinf, o'qituvchi va xona bir vaqtda band emasligini tekshirish
        for sinf in self.sinflar.values():
            boshqa = sinf.jadval[kun].get(dars.raqam)
            if boshqa is None:
                continue
            if sinf.nom == nom:
                raise ValueError("Bu vaqtda sinfda boshqa dars bor.")
            if boshqa.oqituvchi.lower() == dars.oqituvchi.lower():
                raise ValueError(f"O'qituvchi {sinf.nom} sinfida band.")
            if boshqa.xona.lower() == dars.xona.lower():
                raise ValueError(f"Xonada {sinf.nom} sinfi o'tiribdi.")
        self.sinflar.setdefault(nom, Sinf(nom)).jadval[kun][dars.raqam] = dars
        self.saqlash()

    def ochirish(self, nom, kun, raqam):
        if nom not in self.sinflar or raqam not in self.sinflar[nom].jadval[kun]:
            raise ValueError("Bunday dars topilmadi.")
        del self.sinflar[nom].jadval[kun][raqam]
        self.saqlash()

    def saqlash(self):
        data = {nom: {kun: [vars(d) for d in s.jadval[kun].values()] for kun in KUNLAR}
                for nom, s in self.sinflar.items()}
        BAZA.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        matn = "\n\n".join(s.matn() for s in self.sinflar.values())
        HISOBOT.write_text(matn, encoding="utf-8")

    def yuklash(self):
        if not BAZA.exists():
            return
        data = json.loads(BAZA.read_text(encoding="utf-8"))
        for nom, hafta in data.items():
            sinf = self.sinflar[nom] = Sinf(nom)
            for kun, darslar in hafta.items():
                sinf.jadval[kun] = {d["raqam"]: Dars(**d) for d in darslar}


def sorash(matn):
    while not (qiymat := input(matn).strip()):
        print("Bo'sh qoldirmang!")
    return qiymat


def son_sorash(matn, eng_katta):
    while True:
        qiymat = input(matn).strip()
        if qiymat.isdecimal() and 1 <= int(qiymat) <= eng_katta:
            return int(qiymat)
        print(f"1 dan {eng_katta} gacha son kiriting!")


def kun_tanlash():
    print(", ".join(f"{i}-{kun}" for i, kun in enumerate(KUNLAR, 1)))
    return KUNLAR[son_sorash("Kun raqami: ", len(KUNLAR)) - 1]


def main():
    tizim = JadvalTizimi()
    while True:
        print("\n1.Qo'shish  2.O'chirish  3.Sinf jadvali  4.Kunlik jadval  0.Chiqish")
        tanlov = input("Tanlov: ").strip()
        try:
            if tanlov == "1":
                nom = sorash("Sinf (masalan 9-A): ").upper()
                kun = kun_tanlash()
                dars = Dars(son_sorash("Dars raqami: ", 8), sorash("Fan: "),
                            sorash("O'qituvchi: "), sorash("Xona: "))
                tizim.qoshish(nom, kun, dars)
                print("Qo'shildi va faylga yozildi.")
            elif tanlov == "2":
                nom = sorash("Sinf: ").upper()
                tizim.ochirish(nom, kun_tanlash(), son_sorash("Dars raqami: ", 8))
                print("O'chirildi.")
            elif tanlov == "3":
                nom = sorash("Sinf: ").upper()
                sinf = tizim.sinflar.get(nom)
                print(sinf.matn() if sinf else "Bunday sinf yo'q.")
            elif tanlov == "4":
                kun = kun_tanlash()
                for nom, sinf in tizim.sinflar.items():
                    print(f"\n{nom} - {kun}:\n{sinf.kun_matni(kun)}")
            elif tanlov == "0":
                break
            else:
                print("Noto'g'ri tanlov.")
        except ValueError as xato:
            print("Xato:", xato)


if __name__ == "__main__":
    main()