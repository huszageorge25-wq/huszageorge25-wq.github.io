"""Leaduri România: frizerii verificate pe Google Maps (găsite 2026-11-09) + un pub din Sibiu.
Propuneri făcute 2026-12-01. Doar fapte reale din Notion (Google Maps, MERO, Fresha, Wanderlog). Fără citate, fără prețuri inventate."""
from ro_data_rest import POP, VIN, T, FR, OU, BR

H = "https://d2ol7oe51mr4n9.cloudfront.net/user_3IB0uJbZVPl5lDVYEgoQrDqMOSq/{}.jpg"
P = "https://d8j0ntlcm91z4.cloudfront.net/user_3IB0uJbZVPl5lDVYEgoQrDqMOSq/hf_20261109_{}.png"
# poze exemplu refolosite (deja găzduite), marcate „Poză exemplu” în pagină
KRON = (H.format("c0b9d5da-ab0f-473a-8224-10fa5ad71910"), [P.format("125509_50072ed3-7ccf-4fa4-94b5-5e2b6c89666a"), P.format("125509_f3bb45c3-993a-4777-8ff5-a623098bd9df")], None)
BAND = (H.format("fbccb683-502d-4ab1-a864-3249a71ec685"), [P.format("125509_d08f488e-f5db-4d24-8e74-132493d6077a"), P.format("125509_fe7c127c-4dff-489c-86ee-daf9a6fe1491")], None)
MK = (H.format("55c3a262-5d01-4611-b18b-c02abd51bd16"), [P.format("125510_8672a33a-72c6-4680-a886-ef0eebdefc26"), P.format("125510_ef4fb1ea-5673-4f33-bb87-982e7b7ed3e7")], None)
AA = (H.format("40aaa51d-32ef-4941-a9ae-84f70bd15315"), [P.format("095743_b855c145-eb67-4b88-be7c-63ee30958c1f"), P.format("095742_6dca0925-eff6-422f-b348-ecb6b9bbb6a8")], P.format("095742_61792373-d4c7-4470-82fd-1e197346f80e"))

AR = "Archivo:wdth,wght@62..125,500;125,800;125,900"
SVC = [("Tuns", "Clasic sau modern", None), ("Barbă", "Aranjat și conturat", None), ("Tuns + barbă", "Pachetul complet", None), ("Tuns copii", "Pentru cei mici", None)]


def B(slug, name, city, address, zip_, phone, rating, reviews, rating2, book, now, headline, lede, sig, theme, src="Google", services=SVC, cta=None):
    return dict(slug=slug, name=name, kind="barber", city=city, address=address, zip=zip_, phone=phone,
                rating=rating, reviews=reviews, src=src, rating2=rating2, hours=None,
                book=book, cta=cta or ("Programează-te" if book else "Sună pentru programare"),
                headline=headline, lede=lede, services=services, sig=sig, quotes=[], now=now,
                photo=None, photo2=None, theme=theme)


DARK = lambda acc: T("#0E1116", "#F1EDE6", "#9AA3AE", acc, "#161B22", "#0E1116", "Archivo", AR)
LIGHT = lambda acc: T("#F4F1EC", "#1C1A17", "#6B655D", acc, "#EAE5DD", "#FFFFFF", "Fraunces", FR)

SITES = [
  B("rival-barbershop-brasov", "Rival Barbershop & More", "Brașov", "Strada Mureșenilor 3", "500026 Brașov", "0764 754 985",
    4.9, 501, None, None, "un link spre MERO",
    "Tunsoarea bună\nde pe Mureșenilor.", "Tuns și barbă în centrul Brașovului, pe Strada Mureșenilor 3.",
    ("Peste 500 de recenzii.", "Clienții v-au dat nota 4,9 pe Google."), DARK("#C9A227")),
  B("los-barberos-cluj", "Los Barberos", "Cluj-Napoca", "Strada Sobarilor 38a", "Cluj-Napoca", "0773 324 120",
    4.7, 309, "4,93 pe MERO, din 1.059 de evaluări", "https://mero.ro/p/los-barberos", "o pagină de Facebook",
    "Los Barberos,\npe Sobarilor.", "Tuns și barbă în Cluj-Napoca, pe Strada Sobarilor 38a. Programare online.",
    ("Peste 1.000 de evaluări pe MERO.", "Clienții v-au dat 4,93 pe MERO și 4,7 pe Google."), DARK("#D9643A")),
  B("urs-barber-shop-brasov", "Urs Barber Shop", "Brașov", "Strada Lungă 48", "500058 Brașov", "0770 305 752",
    4.9, 261, "4,99 pe MERO, din 15.177 de evaluări", "https://mero.ro/p/urs-barber-shop", "un profil MERO",
    "15.177 de evaluări\npe MERO.", "Tuns și barbă pe Strada Lungă 48, Brașov. Programare online, direct pe MERO.",
    ("15.177 de evaluări pe MERO.", "Nota 4,99 pe MERO și 4,9 pe Google. Puține frizerii din Brașov au atâtea."), DARK("#B8864B")),
  B("flossy-studio-cluj", "Flossy Studio", "Cluj-Napoca", "Strada Răsăritului 73", "Cluj-Napoca", "0761 948 459",
    5.0, 254, None, "https://www.fresha.com/a/flossy-studio-cluj-napoca-cluj-napoca-strada-rasaritului-73-hx68uq94", "un profil Fresha",
    "Nota 5,0.\nDin 254 de recenzii.", "Flossy Studio, Strada Răsăritului 73, Cluj-Napoca. Programare online, pe Fresha.",
    ("Nota maximă pe Google.", "254 de clienți v-au lăsat o recenzie, toate împreună dau 5,0."), LIGHT("#2F6F8F")),
  B("sir-moustache-brasov", "SIR Moustache Barbershop", "Brașov", "Strada Alexandru cel Bun 25, ap. 7", "Brașov", "0757 330 431",
    4.9, 203, "4,98 pe MERO, din 1.824 de evaluări", "https://mero.ro/p/sir-moustache-barbershop", "un profil MERO",
    "Mustață, barbă,\ntuns. Ca la carte.", "SIR Moustache Barbershop, Strada Alexandru cel Bun 25, Brașov. Programare online pe MERO.",
    ("Peste 1.800 de evaluări pe MERO.", "Nota 4,98 pe MERO și 4,9 pe Google."), LIGHT("#8A2E2E")),
  B("lookb-studio-fagaras", "LooK.b.Studio", "Făgăraș", "Strada Nicolae Bălcescu nr. 5 (parter, clădirea Universal Negoiu)", "Făgăraș", "0784 663 680",
    5.0, 176, "5,0 pe MERO, din 2.259 de evaluări", "https://mero.ro/p/lookbstudio", "o pagină de Facebook",
    "Frizerie și manichiură\nîn Făgăraș.", "LooK.b.Studio, Strada Nicolae Bălcescu 5, Făgăraș. Frizerie și manichiură, cu programare online.",
    ("Nota 5,0 peste tot.", "5,0 pe Google din 176 de recenzii și 5,0 pe MERO din 2.259 de evaluări."), LIGHT("#B0567A"),
    services=[("Tuns", "Pentru el", None), ("Barbă", "Aranjat și conturat", None), ("Manichiură", "Pentru ea", None), ("Programare online", "Direct pe MERO", None)]),
  B("razvan-barbershop-alba-iulia", "Razvan Barbershop", "Alba Iulia", "Strada Bogdan Petriceicu Hasdeu 35", "Alba Iulia", "0756 301 585",
    4.8, 160, "4,98 pe MERO, din 1.658 de evaluări", "https://mero.ro/p/razvan-barbershop", "un profil MERO",
    "Răzvan,\nfrizerul din Hasdeu.", "Razvan Barbershop, Strada B. P. Hasdeu 35, Alba Iulia. Tuns și barbă, cu programare online.",
    ("Peste 1.600 de evaluări pe MERO.", "Nota 4,98 pe MERO și 4,8 pe Google."), DARK("#4FA3A5")),
  B("aspect-salon-fagaras", "Aspect Salon", "Făgăraș", "Strada Tudor Vladimirescu F, ap. 3", "Făgăraș", "0762 944 799",
    4.8, 126, "4,98 pe MERO, din 2.464 de evaluări", "https://mero.ro/p/gentleman", "un profil MERO",
    "Aspect impecabil,\nîn Făgăraș.", "Aspect Salon, Strada Tudor Vladimirescu, Făgăraș. Tuns și barbă, cu programare online.",
    ("Peste 2.400 de evaluări pe MERO.", "Nota 4,98 pe MERO și 4,8 pe Google."), DARK("#C9A227")),
  B("the-bros-team-cluj", "The Bros Team Men Salon", "Cluj-Napoca", "Strada Cuza Vodă 16, ap. 12", "Cluj-Napoca", "0772 210 542",
    4.8, 101, "5,0 pe Fresha, din 678 de evaluări", "https://www.fresha.com/a/the-bros-team-men-salon-cluj-napoca-ap12-strada-cuza-voda-16-nmf1x4fo", "un profil Fresha",
    "Salon pentru bărbați,\npe Cuza Vodă.", "The Bros Team Men Salon, Strada Cuza Vodă 16, Cluj-Napoca. Programare online, pe Fresha.",
    ("5,0 pe Fresha.", "678 de evaluări pe Fresha și nota 4,8 pe Google."), LIGHT("#2E5E4E")),
  dict(slug="the-corner-factory-sibiu", name="The Corner Factory", kind="cafe", city="Sibiu",
       address="Strada Vasile Cârlova 6", zip="Sibiu", phone="0740 259 291",
       rating=4.4, reviews=1386, src="Google", rating2=None, hours=None,
       book=None, cta="Sună pentru rezervare",
       headline="Pub și mâncare bună\npe Cârlova.", lede="The Corner Factory pub & more, Strada Vasile Cârlova 6, Sibiu.",
       services=[("Pub", "Bere și băuturi", None), ("Mâncare", "Pentru o seară cu prietenii", None), ("Rezervări", "Pentru grupuri", None)],
       sig=("Peste 1.300 de recenzii.", "Clienții v-au dat nota 4,4 pe Google."),
       quotes=[], now="o pagină de Facebook", photo=None, photo2=None,
       theme=T("#121212", "#F2EDE4", "#A39C92", "#E0A43B", "#1B1B1B", "#121212", "Outfit", OU)),
]

KRON = (KRON[0], KRON[1], KRON[1][1])
BAND = (BAND[0], BAND[1], BAND[1][1])
MK = (MK[0], MK[1], MK[1][1])
PUB = (POP[0], [POP[1][0], VIN[1][0]], POP[2])
IMG = {"rival-barbershop-brasov": KRON, "los-barberos-cluj": BAND, "urs-barber-shop-brasov": MK, "flossy-studio-cluj": AA,
       "sir-moustache-brasov": BAND, "lookb-studio-fagaras": AA, "razvan-barbershop-alba-iulia": KRON, "aspect-salon-fagaras": MK,
       "the-bros-team-cluj": AA, "the-corner-factory-sibiu": PUB}
