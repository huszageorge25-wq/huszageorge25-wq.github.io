"""Leaduri România pentru lista de apeluri din 2026-12-09. Propuneri făcute 2026-12-09.
Doar fapte reale din Notion (Google Maps, MERO, Wanderlog, hopsa.io, kompas.ro). Fără citate, fără prețuri inventate."""
from ro_data_rest import VIN, POP, GAL, T, FR, OU, BR, DAYS
from ro_data_frizerii2 import KRON, BAND, MK, AA, DARK, LIGHT, SVC, B
from ro_data_stoma import U as ST_U, PX as ST_PX

PX = "https://images.pexels.com/photos/{0}/pexels-photo-{0}.jpeg?auto=compress&cs=tinysrgb&w={1}"
AR = "Archivo:wght@500;800;900"


def H(mf, sa, su):
    d = {k: mf for k in DAYS[:5]}
    d["Sat"], d["Sun"] = sa, su
    return d


SITES = [
  dict(slug="dr-crac-timisoara", name="Dr. Crăc", kind="barber", city="Timișoara",
       address="Calea Torontalului nr. 64", zip="300668 Timișoara", phone="0760 609 090",
       rating=4.9, reviews=210, src="Google", rating2=None,
       hours={"Mon": "9:00-17:00", "Tue": "9:00-17:00", "Wed": "9:00-18:00", "Thu": "9:00-18:00", "Fri": "9:00-15:00", "Sat": None, "Sun": None},
       book=None, cta="Sună pentru programare",
       headline="Implant, albire, fațete.\nPe Calea Torontalului.", lede="Cabinetul stomatologic dr. Bogdan Crăc, Calea Torontalului 64, Timișoara. Programări la telefon.",
       services=[("Albire dentară", None, "1.000 lei"), ("Implant Bredent", "Implantologie, inclusiv all-on-4 / all-on-6", "de la 3.000 lei"),
                 ("Chirurgie dento-alveolară", None, None), ("Fațete și coroane", None, None), ("Endodonție", "Tratamente de canal", None)],
       sig=("Nota 4,9 din 210 recenzii.", "Pacienții din Timișoara v-au dat nota 4,9 pe Google."),
       quotes=[], now="niciun site", photo=ST_PX, photo2=ST_U,
       theme=T("#F2F6F7", "#10232A", "#5B6E74", "#1F8A9B", "#E3ECEE", "#FFFFFF", "Fraunces", FR)),
  dict(slug="atelier-specialty-coffee-sighisoara", name="Atelier Specialty Coffee", kind="cafe", city="Sighișoara",
       address="Strada Octavian Goga 6", zip="545400 Sighișoara", phone="0746 785 266",
       rating=4.9, reviews=1007, src="Google", rating2=None, hours=None,
       book=None, cta="Sună-ne",
       headline="Cafea de specialitate\nsub Cetate.", lede="Atelier Specialty Coffee, Strada Octavian Goga 6, Sighișoara.",
       services=[("Cafea de specialitate", "Espresso și filtru", None), ("Meniul pe telefon", "Pe site-ul final, cu prețurile voastre", None), ("Pentru turiști", "Meniu în română și engleză", None)],
       sig=("Peste 1.000 de recenzii.", "Clienții și turiștii v-au dat nota 4,9 pe Google."),
       quotes=[], now="un site pe o adresă tehnică de test (coffee-shop-project-0001.web.app), nu pe un domeniu al vostru", photo=None, photo2=None,
       theme=T("#F5F0E8", "#2A1E16", "#6E6258", "#B5651D", "#ECE4D8", "#FFFFFF", "Fraunces", FR)),
  B("mens-house-barber-brasov", "MEN'S HOUSE BARBER", "Brașov", "Str. Zorilor nr. 15", "Brașov", "0754 507 777",
    5.0, 17, "4,99 pe MERO, din 754 de evaluări", None, "un profil MERO",
    "Men's House,\npe Strada Zorilor.", "Tuns și barbă în Brașov, pe Strada Zorilor 15. Programare la telefon.",
    ("Peste 750 de evaluări pe MERO.", "Nota 4,99 pe MERO și 5,0 pe Google."), DARK("#C9A227")),
  B("helsdorfer-barbershop-brasov", "The Helsdorfer Barbershop", "Brașov", "Strada 13 Decembrie nr. 30", "Brașov", "0721 870 745",
    5.0, 47, "5,0 pe MERO, din 2.918 de evaluări", "https://mero.ro/p/the-helsdorfer-barbershop", "un profil MERO",
    "Aproape 3.000\nde evaluări de 5.", "The Helsdorfer Barbershop, Strada 13 Decembrie 30, Brașov. Programare online, direct pe MERO.",
    ("Nota 5,0 peste tot.", "5,0 pe MERO din 2.918 evaluări și 5,0 pe Google."), LIGHT("#2F5D50")),
  B("frizeria-licurici-brasov", "Frizeria Licurici", "Brașov", "Strada Mihai Viteazul 118", "500183 Brașov", "0723 543 457",
    4.7, 554, "4,94 pe MERO, din 5.001 de evaluări", None, "un site vechi, cu cele mai noi date din 2020",
    "Peste 5.000\nde evaluări pe MERO.", "Frizeria Licurici, Strada Mihai Viteazul 118, Brașov. Programare la telefon.",
    ("Peste 5.000 de evaluări pe MERO.", "Nota 4,94 pe MERO și 4,7 pe Google din 554 de recenzii."), DARK("#E0A43B")),
  dict(slug="alba-motor-alba-iulia", name="Alba Motor", kind="barber", city="Alba Iulia",
       address="Strada Tudor Vladimirescu 42", zip="510001 Alba Iulia", phone="0258 810 057",
       rating=4.4, reviews=241, src="kompas.ro", rating2=None, hours=H("9:00-18:00", "9:00-13:00", None),
       book=None, cta="Sună pentru programare",
       headline="Service, ITP și tinichigerie.\nLa o singură adresă.", lede="Alba Motor, Strada Tudor Vladimirescu 42, Alba Iulia. Luni-vineri 9-18, sâmbătă 9-13.",
       services=[("Service autorizat RAR", "Toate mărcile", None), ("Mecanică", None, None), ("Tinichigerie și vopsitorie", None, None),
                 ("Stație ITP", None, None), ("Piese", None, None), ("Schimb anvelope", None, None)],
       sig=("Deschis și sâmbăta.", "Luni-vineri 9-18, sâmbătă 9-13: service, ITP și tinichigerie la aceeași adresă."),
       quotes=[], now="doar pagina castrol.com, nu un site al vostru", photo=PX.format(4489749, 2000), photo2=PX.format(13065690, 1400),
       theme=T("#F3F2EF", "#14171C", "#5E636B", "#1D6FD1", "#E7E5E0", "#FFFFFF", "Archivo", AR)),
  dict(slug="consomme-bistro-sibiu", name="Consommé Bistro", kind="restaurant", city="Sibiu",
       address="Strada Ioan Lupaș", zip="Sibiu", phone="0269 565 591",
       rating=4.6, reviews=403, src="Google", rating2=None,
       hours={"Mon": None, "Tue": None, "Wed": "17:00-23:00", "Thu": "13:00-23:00", "Fri": "13:00-23:00", "Sat": "13:00-23:00", "Sun": "13:00-23:00"},
       book=None, cta="Rezervă o masă",
       headline="Bistro pe\nStrada Ioan Lupaș.", lede="Consommé Bistro, Strada Ioan Lupaș, Sibiu. Miercuri 17-23, joi-duminică 13-23.",
       services=[("Meniul bistroului", "Pe site-ul final, cu felurile și prețurile voastre", None), ("Rezervări", "Un click și ne sunați", None)],
       sig=("Peste 400 de recenzii.", "Oaspeții v-au dat nota 4,6 pe Google."),
       quotes=[], now="niciun site", photo=None, photo2=None,
       theme=T("#121212", "#F2EDE4", "#A39C92", "#C9895A", "#1B1B1B", "#121212", "Fraunces", FR)),
]

IMG = {"dr-crac-timisoara": (ST_PX, [ST_U], None),
       "atelier-specialty-coffee-sighisoara": GAL,
       "mens-house-barber-brasov": (KRON[0], KRON[1], KRON[1][1]),
       "helsdorfer-barbershop-brasov": (AA[0], AA[1], AA[2]),
       "frizeria-licurici-brasov": (MK[0], MK[1], MK[1][1]),
       "alba-motor-alba-iulia": (PX.format(4489749, 2000), [PX.format(13065690, 1400)], None),
       "consomme-bistro-sibiu": VIN}
