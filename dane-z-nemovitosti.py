from math import ceil

class Locality:
    def __init__(self,name,locality_coefficient):
        self.name = name
        self.locality_coefficient = locality_coefficient
#třída Locality označuje lokalitu nemovitosti
#name je název katastru/ obce
#locality_coefficient je koeficient k výpočtu daně

class Property:
    def __init__(self,locality):
        self.locality= locality
#Locality je objekt třídy Locality

class Estate(Property):
    def __init__(self,locality,estate_type,area):
        super().__init__(locality)
        self.estate_type = estate_type
        self.area = area
#estate_type = typ pozemku
#area = plocha pozemku v m2
#daň= plocha pozemku x koeficient podle typu pozemku ( atribut estate_type)
    def calculate_tax(self):
        if self.estate_type == "land":
            coef = 0.85
        elif self.estate_type == "building site":
            coef = 9
        elif self.estate_type == "forrest":
            coef = 0.35
        elif self.estate_type == "garden":
            coef = 2
        else:
            print("chyba")
            return 0

        tax = self.area * coef * self.locality.locality_coefficient
        return ceil(tax)       
# TEST:
# tax = area * coef(podle estate_type) * locality coeficient 
les = Locality("les",2)
pozemek = Estate(les, "forrest",500)
print(pozemek.calculate_tax())

class Residence (Property):
    def __init__(self,locality,area,commercial):
        super().__init__(locality)
        self.area = area #podlahová plocha bytu / domu
        self.commercial = commercial #hodnota, která určuje jestli je nemovitost použiívaná k podnikání
    def calculate_tax(self):
        tax = self.area * self.locality.locality_coefficient * 15
        if self.commercial:
            tax *= 2
        return ceil(tax)  
lokalita_byt = Locality("byt",3)
byt = Residence(lokalita_byt,60,True)
print(byt.calculate_tax())
#---PŘÍKLADY----
lokalita_pole = Locality("Zemedělský pozemek",0.8)
pole = Estate(lokalita_pole,"land",900)
print(pole.calculate_tax())

dum_manetin = Locality("dům",0.8)
dum = Residence(dum_manetin,120,False)
print(dum.calculate_tax())

kancelar_brno = Locality("Kancelář v Brně", 3)
kancelar = Residence(kancelar_brno,90,True)
print(kancelar.calculate_tax())