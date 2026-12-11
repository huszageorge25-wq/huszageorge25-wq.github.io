"""Leaduri România: restaurant, Pitești (găsit 2026-12-09, propunere 2026-12-11). Doar fapte reale (date Google prin Wanderlog)."""
from ro_data_rest import VIN, T, FR

SITES = [
  dict(slug="trattoria-garden-pub-pitesti", name="Trattoria by Garden Pub", kind="cafe", city="Pitești",
       address="Strada Griviței 7", zip="110011 Pitești", phone="0786 029 273",
       rating=4.5, reviews=1327, src="Google", rating2=None,
       hours={d: "10:00-23:30" for d in ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]},
       book=None, cta="Rezervă o masă",
       headline="Paste de casă\npe Griviței.", lede="Trattoria by Garden Pub, Strada Griviței 7, Pitești. Bucătărie italiană, deschis zilnic 10-23:30.",
       services=[("Paste de casă", None, None), ("Somon", None, None), ("Fructe de mare", None, None), ("Meniul pe telefon", "Pe site-ul final, cu prețurile voastre", None)],
       sig=("Peste 1.300 de recenzii.", "Oaspeții din Pitești v-au dat nota 4,5 pe Google."),
       quotes=[], now="doar un meniu QR", photo=VIN[0], photo2=VIN[2],
       theme=T("#F7F1E8", "#22201A", "#6E665A", "#A8322B", "#EDE4D6", "#FFFFFF", "Fraunces", FR)),
]

IMG = {"trattoria-garden-pub-pitesti": VIN}
