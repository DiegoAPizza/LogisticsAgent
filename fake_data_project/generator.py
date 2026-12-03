import random
from datetime import date, timedelta
from faker import Faker

from models import Shipment, Inventory, Route

fake = Faker("es_AR")

random.seed(42)
Faker.seed(42)

CITIES = [
    "Buenos Aires",
    "Córdoba",
    "Rosario",
    "Mendoza",
    "Mar del Plata",
    "Salta",
    "Tucumán",
    "Neuquén",
    "Santa Fe",
    "San Juan"
]

CARRIERS = ["DHL", "FedEx", "Andreani", "Correo Argentino", "OCA"]

PRODUCTS = [
    "Laptop Dell",
    "Monitor Samsung",
    "Teclado Logitech",
    "Mouse Logitech",
    "Notebook Lenovo",
    "Impresora HP",
    "Disco SSD Kingston",
    "Memoria RAM Corsair",
    "Router TP-Link",
    "Tablet Samsung"
]


def generate_shipments(session):

    statuses = (
        ["delayed"] * 30 +
        ["in_transit"] * 50 +
        ["delivered"] * 20
    )

    random.shuffle(statuses)

    shipments = []

    for i in range(100):

        status = statuses[i]

        estimated = fake.date_between(
            start_date="-5d",
            end_date="+10d"
        )

        actual = None

        if status == "delayed":
            estimated = fake.date_between(
                start_date="-10d",
                end_date="-1d"
            )

        elif status == "delivered":
            actual = estimated + timedelta(
                days=random.randint(-2, 2)
            )

        origin = random.choice(CITIES)

        destination = random.choice(
            [city for city in CITIES if city != origin]
        )

        shipment = Shipment(
            shipment_id=f"SHP-{i+1:03d}",
            origin=origin,
            destination=destination,
            status=status,
            estimated_delivery=estimated,
            actual_delivery=actual,
            carrier=random.choice(CARRIERS),
            weight_kg=round(random.uniform(0.5, 50), 2)
        )

        shipments.append(shipment)

    session.add_all(shipments)


def generate_inventory(session):

    products = []

    for i in range(50):

        reorder_point = random.randint(10, 50)

        # Exactamente 20% con stock bajo
        if i < 10:
            quantity = random.randint(0, reorder_point - 1)
        else:
            quantity = random.randint(
                reorder_point,
                reorder_point + 100
            )

        product = Inventory(
            product_id=f"PRD-{i+1:03d}",
            product_name=f"{random.choice(PRODUCTS)} {i+1}",
            warehouse=random.choice(CITIES),
            quantity=quantity,
            reorder_point=reorder_point,
            last_updated=fake.date_between(
                start_date="-30d",
                end_date="today"
            )
        )

        products.append(product)

    session.add_all(products)


def generate_routes(session):

    routes = []

    for i in range(20):

        origin = random.choice(CITIES)

        destination = random.choice(
            [city for city in CITIES if city != origin]
        )

        avg_days = random.randint(1, 7)

        # Exactamente 30% con retrasos
        if i < 6:
            current_days = avg_days + random.randint(1, 4)
        else:
            current_days = random.randint(1, avg_days)

        route = Route(
            route_id=f"RTE-{i+1:03d}",
            origin=origin,
            destination=destination,
            avg_transit_days=avg_days,
            current_transit_days=current_days,
            carrier=random.choice(CARRIERS)
        )

        routes.append(route)

    session.add_all(routes)