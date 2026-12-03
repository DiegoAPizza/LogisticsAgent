from sqlalchemy import Column, String, Integer, Float, Date
from database import Base


class Shipment(Base):
    __tablename__ = "shipments"

    shipment_id = Column(String, primary_key=True)
    origin = Column(String)
    destination = Column(String)
    status = Column(String)
    estimated_delivery = Column(Date)
    actual_delivery = Column(Date, nullable=True)
    carrier = Column(String)
    weight_kg = Column(Float)


class Inventory(Base):
    __tablename__ = "inventory"

    product_id = Column(String, primary_key=True)
    product_name = Column(String)
    warehouse = Column(String)
    quantity = Column(Integer)
    reorder_point = Column(Integer)
    last_updated = Column(Date)


class Route(Base):
    __tablename__ = "routes"

    route_id = Column(String, primary_key=True)
    origin = Column(String)
    destination = Column(String)
    avg_transit_days = Column(Integer)
    current_transit_days = Column(Integer)
    carrier = Column(String)