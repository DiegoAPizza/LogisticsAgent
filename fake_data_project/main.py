from database import engine, SessionLocal, Base
from generator import (
    generate_shipments,
    generate_inventory,
    generate_routes
)


def main():

    Base.metadata.create_all(bind=engine)

    session = SessionLocal()

    try:

        generate_shipments(session)
        generate_inventory(session)
        generate_routes(session)

        session.commit()

        print("Datos insertados correctamente!")
        print("100 shipments")
        print("50 inventory products")
        print("20 routes")

    except Exception as e:

        session.rollback()
        print(f"Error: {e}")

    finally:
        session.close()


if __name__ == "__main__":
    main()