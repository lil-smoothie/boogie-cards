# Voorbeeldmodel: eenvoudige gsm-houder voor op het bureau. Alle maten in mm.
import cadquery as cq

breedte = 80        # breedte van de houder
diepte = 70         # diepte van de voet
dikte = 4           # wanddikte
hoek = 65           # hoek van de rugleuning (graden t.o.v. horizontaal)
rug_hoogte = 90
gleuf = 12          # ruimte voor de gsm (dikte + hoes)
lip_hoogte = 14

voet = cq.Workplane("XY").box(breedte, diepte, dikte, centered=(True, False, False))

rug = (cq.Workplane("XY")
       .box(breedte, dikte, rug_hoogte, centered=(True, False, False))
       .rotate((0, 0, 0), (1, 0, 0), -(90 - hoek))
       .translate((0, diepte - 22, dikte)))

lip_y = diepte - 22 - gleuf - dikte
lip = (cq.Workplane("XY")
       .box(breedte, dikte, lip_hoogte, centered=(True, False, False))
       .translate((0, lip_y, dikte)))

kabelgat = cq.Workplane("XY").box(16, diepte, dikte * 3, centered=(True, False, False)).translate((0, lip_y, -dikte))

resultaat = voet.union(rug).union(lip).cut(kabelgat)
