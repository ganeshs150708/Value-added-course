# SpecCore - Smart PC Component Recommendation System

components = [
    {
        "name": "AMD Ryzen 5 5600",
        "type": "CPU",
        "performance": 85,
        "price": 11500
    },
    {
        "name": "Intel Core i5-12400F",
        "type": "CPU",
        "performance": 90,
        "price": 13500
    },
    {
        "name": "AMD Ryzen 7 5700X",
        "type": "CPU",
        "performance": 94,
        "price": 16500
    },
    {
        "name": "NVIDIA RTX 3060",
        "type": "GPU",
        "performance": 82,
        "price": 25000
    },
    {
        "name": "AMD RX 6600",
        "type": "GPU",
        "performance": 78,
        "price": 21000
    },
    {
        "name": "NVIDIA RTX 4060",
        "type": "GPU",
        "performance": 92,
        "price": 30000
    },
    {
        "name": "Kingston 16GB DDR4",
        "type": "RAM",
        "performance": 75,
        "price": 3500
    },
    {
        "name": "Corsair 16GB DDR4",
        "type": "RAM",
        "performance": 80,
        "price": 4200
    }
]


def calculate_value(component):
    """Calculate performance-to-price ratio."""
    return component["performance"] / component["price"]


def display_components():
    print("\n========== AVAILABLE COMPONENTS ==========")

    for component in components:
        value = calculate_value(component)

        print(f"\nName        : {component['name']}")
        print(f"Type        : {component['type']}")
        print(f"Performance : {component['performance']}")
        print(f"Price       : ₹{component['price']}")
        print(f"Value Score : {value:.5f}")


def recommend_component(component_type, budget):
    suitable = []

    for component in components:
        if (
            component["type"].lower() == component_type.lower()
            and component["price"] <= budget
        ):
            component_copy = component.copy()
            component_copy["value"] = calculate_value(component)
            suitable.append(component_copy)

    if not suitable:
        print("\n❌ No suitable component found.")
        return

    suitable.sort(key=lambda x: x["value"], reverse=True)

    print("\n========== RECOMMENDATION ==========")

    best = suitable[0]

    print(f"Component   : {best['name']}")
    print(f"Type        : {best['type']}")
    print(f"Performance : {best['performance']}")
    print(f"Price       : ₹{best['price']}")
    print(f"Value Score : {best['value']:.5f}")

    print("\nOther suitable options:")

    for component in suitable[1:]:
        print(
            f"- {component['name']} | "
            f"₹{component['price']} | "
            f"Performance: {component['performance']}"
        )


def main():
    print("==========================================")
    print("   SPECCORE - SMART PC COMPONENT SYSTEM")
    print("==========================================")

    while True:
        print("\n1. View Components")
        print("2. Get Recommendation")
        print("3. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            display_components()

        elif choice == "2":
            component_type = input(
                "\nEnter component type (CPU/GPU/RAM): "
            )

            try:
                budget = float(
                    input("Enter your maximum budget (₹): ")
                )

                recommend_component(component_type, budget)

            except ValueError:
                print("❌ Please enter a valid budget.")

        elif choice == "3":
            print("\nThank you for using SpecCore!")
            break

        else:
            print("❌ Invalid choice. Try again.")


if __name__ == "__main__":
    main()