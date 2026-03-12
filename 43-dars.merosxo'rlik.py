class hayvon:
    def __init__(self, oyoqlar, dumi, yunglimi, tishlarsoni, ovoz):
        self.oyoqlar = oyoqlar
        self.dumi = dumi
        self.yunglimi = yunglimi
        self.tishlarsoni = tishlarsoni
        self.ovoz = ovoz
        
    def ovozi(self):
        print(self.ovoz)
    
class Mushuk(hayvon):
    def ovozi(self):
        print(self.ovoz)
        
class Kuchuk(hayvon):
    def ovozi(self):
        print(self.ovoz)
        
class Ilon(hayvon):
    zaharlimi = 'ha'
    def ovozi(self):
        print(self.ovoz)
        
        
class ot(hayvon):
    def ovozi(self):
        print(self.ovoz)


mushuk1 = Mushuk(4, "bor", "ha", 20, "miyavv")
kuchuk1 = Kuchuk(4, "bor", "ha", 25, "vov")
ilon = Ilon(0, "bor", "yoq", 4, "chssss")
mushuk1.ovozi()
kuchuk1.ovozi()
ilon.ovozi()
print(Ilon.zaharlimi)