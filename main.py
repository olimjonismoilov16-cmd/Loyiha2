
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
