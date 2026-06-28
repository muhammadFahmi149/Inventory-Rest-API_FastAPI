import random
from faker import Faker

from app.core.database import SessionLocal
from app.models import Category, Supplier, Item

fake = Faker("id_ID")

db = SessionLocal()

TOTAL_ITEMS = 100

# category
def seed_categories():

    categories = [
        "Elektronik",
        "Perabotan",
        "Pakaian",
        "Makanan",
        "Aksesoris"
    ]

    inserted = 0

    for category_name in categories:

        exists = db.query(Category).filter(
            Category.name == category_name
        ).first()

        if not exists:

            db.add(
                Category(
                    name=category_name
                )
            )

            inserted += 1

    db.commit()

    print(f"✓ Category : +{inserted}")


# suppler
def seed_suppliers():

    suppliers = [

        {
            "name": "PT Alpha Teknologi",
            "contact_person": "Andi Saputra",
            "phone": "081111111111"
        },

        {
            "name": "PT Nusantara Supply",
            "contact_person": "Budi Santoso",
            "phone": "082222222222"
        },

        {
            "name": "CV Maju Bersama",
            "contact_person": "Citra Lestari",
            "phone": "083333333333"
        },

        {
            "name": "PT Sumber Makmur",
            "contact_person": "Dewi Anggraini",
            "phone": "084444444444"
        },

        {
            "name": "CV Global Trading",
            "contact_person": "Eko Prasetyo",
            "phone": "085555555555"
        }

    ]

    inserted = 0

    for supplier in suppliers:

        exists = db.query(Supplier).filter(
            Supplier.name == supplier["name"]
        ).first()

        if not exists:

            db.add(
                Supplier(**supplier)
            )

            inserted += 1

    db.commit()

    print(f"✓ Supplier : +{inserted}")

# item
def seed_items():

    categories = db.query(Category).all()
    suppliers = db.query(Supplier).all()

    if not categories or not suppliers:
        print("Category atau Supplier belum tersedia.")
        return

    inserted = 0

    while inserted < TOTAL_ITEMS:

        item_name = fake.unique.word().title() + " " + fake.word().title()

        exists = db.query(Item).filter(
            Item.name == item_name
        ).first()

        if exists:
            continue

        item = Item(
            name=item_name,
            category_id=random.choice(categories).id,
            supplier_id=random.choice(suppliers).id,
            quantity=random.randint(10, 500),
            price=random.randint(10000, 5000000)
        )

        db.add(item)

        inserted += 1

    db.commit()

    print(f"✓ Item : +{inserted}")

def main():
    print("=" * 40)
    print("Inventory Seeder")
    print("=" * 40)

    seed_categories()
    seed_suppliers()
    seed_items()

    print("=" * 40)
    print("Seeder selesai.")
    print("=" * 40)

    db.close()

if __name__ == "__main__":
    main()