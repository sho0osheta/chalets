# ==========================================
# Azure Beach Chalets Booking System
# ==========================================

# --- Step 1: Chalets as a Dictionary of Dictionaries ---

chalets = {
    "C101": {
        "type": "Sea Front Villa",
        "capacity": 8,
        "price_night": 1800,
        "amenities": ["Private Pool", "BBQ", "Sea View", "Jacuzzi"]
    },

    "C102": {
        "type": "Garden Chalet",
        "capacity": 4,
        "price_night": 900,
        "amenities": ["Garden", "BBQ", "Parking"]
    },

    "C103": {
        "type": "Family Villa",
        "capacity": 10,
        "price_night": 2400,
        "amenities": ["Private Pool", "BBQ", "Sea View", "Game Room"]
    },

    "C104": {
        "type": "Couples Cabin",
        "capacity": 2,
        "price_night": 650,
        "amenities": ["Sea View", "Jacuzzi", "Romantic Setup"]
    }
}

# --- Step 2: Activities as a Set ---

available_activities = {
    "Jet Ski",
    "Banana Boat",
    "Snorkeling",
    "Kayaking",
    "Fishing Trip",
    "Sunset Cruise"
}

# --- Step 3: Helper Function to Display Chalets ---

def show_chalets():
    print("\nAvailable Chalets:")
    print("-" * 60)

    for code, info in chalets.items():
        print(
            f"{code}: {info['type']:20} | "
            f"Up to {info['capacity']} guests | "
            f"{info['price_night']} SAR/night"
        )

# --- Step 4: Save Booking to a File ---

def save_booking(guest, chalet_code, nights, activities, total):
    try:
        with open("bookings.txt", "a", encoding="utf-8") as f:
            f.write(f"Guest: {guest}\n")
            f.write(f"Chalet: {chalet_code}\n")
            f.write(f"Nights: {nights}\n")
            f.write(f"Activities: {', '.join(activities)}\n")
            f.write(f"Total: {total} SAR\n")
            f.write("-" * 40 + "\n")

        print("Booking saved successfully.")

    except IOError:
        print("Error saving booking.")

# --- Step 5: Main Program ---

print("=" * 50)
print("Welcome to Azure Beach Chalets")
print("=" * 50)

guest_name = input("Enter guest name: ")

show_chalets()

while True:
    code = input("Enter chalet code (e.g. C101): ").upper()

    if code not in chalets:
        print("Chalet not found. Try again.")
        continue

    break

selected = chalets[code]

while True:
    try:
        nights = int(input("Enter number of nights: "))

        if nights <= 0:
            print("Nights must be positive.")
            continue

        break

    except ValueError:
        print("Please enter a valid number.")

# --- Step 6: Activities Selection Using Sets ---

print("\nAvailable Beach Activities:")

for a in available_activities:
    print(f" - {a}")

chosen_activities = set()

print("\nType activities one by one (type 'done' when finished):")

while True:
    activity = input("Activity: ").title()

    if activity == "Done":
        break

    if activity in available_activities:
        chosen_activities.add(activity)
        print(f"Added: {activity}")
    else:
        print(f"'{activity}' not available.")

# --- Step 7: Calculate Total Cost ---

chalet_cost = selected["price_night"] * nights
activities_cost = len(chosen_activities) * 150
total = chalet_cost + activities_cost

# --- Step 8: Display Booking Summary ---

print("\n" + "=" * 50)
print(f"Booking Summary for: {guest_name}")
print("=" * 50)

print(f"Chalet          : {code} - {selected['type']}")
print(f"Capacity        : Up to {selected['capacity']} guests")
print(f"Nights          : {nights}")
print(f"Chalet cost     : {chalet_cost} SAR")
print(f"Amenities       : {', '.join(selected['amenities'])}")

print(
    f"Activities      : {', '.join(chosen_activities) if chosen_activities else 'None'}"
)

print(f"Activities cost : {activities_cost} SAR")
print(f"Total cost      : {total} SAR")
print("=" * 50)

# --- Step 9: Save Booking ---

save_booking(
    guest_name,
    code,
    nights,
    chosen_activities,
    total
)