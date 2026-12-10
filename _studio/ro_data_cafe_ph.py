"""Leaduri România: cafenele, Ploiești (găsite 2026-12-10). Doar fapte reale (date Google prin Wanderlog)."""
from ro_data_rest import POP, T, BR

SITES = [
  dict(slug="room26-coffeebar-ploiesti", name="Room26 Coffeebar", kind="cafe", city="Ploiești",
       address="Bulevardul Independenței 26", zip="100028 Ploiești", phone="0734 819 084",
       rating=4.7, reviews=365, src="Google", rating2=None,
       hours={"Mon": "8:00-18:00", "Tue": "8:00-18:00", "Wed": "8:00-18:00", "Thu": "8:00-18:00", "Fri": "8:00-18:00", "Sat": "10:00-18:00", "Sun": "10:00-18:00"},
       book=None, cta="Sună-ne",
       headline="Cafea bună\npe Independenței.", lede="Room26 Coffeebar, Bulevardul Independenței 26, Ploiești. Luni-vineri 8-18, weekend 10-18.",
       services=[("Cafea", "Espresso și băuturi pe bază de cafea", None), ("Meniul pe telefon", "Pe site-ul final, cu prețurile voastre", None), ("Deschis în weekend", "Sâmbătă și duminică 10-18", None)],
       sig=("Nota 4,7 din 365 de recenzii.", "Clienții din Ploiești v-au dat nota 4,7 pe Google."),
       quotes=[], now="doar pagina de Facebook", photo=POP[0], photo2=POP[2],
       theme=T("#F4EFE9", "#231B16", "#6C625A", "#B4532A", "#EAE2D8", "#FFFFFF", "Bricolage Grotesque", BR)),
]

IMG = {"room26-coffeebar-ploiesti": POP}
