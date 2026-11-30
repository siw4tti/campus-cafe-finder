# Campus Cafe & Restaurant Finder

import json
import os

# 1. Place Class

class Place:

    def __init__(self, name, category, location, rating, price):
        self.name = name
        self.category = category
        self.location = location
        self.rating = rating
        self.price = price

    def display_info(self):
        print("\nName:", self.name)
        print("Category:", self.category)
        print("Location:", self.location)
        print("Rating:", self.rating)
        print("Price:", self.price)

# 2. Cafe Class

class Cafe(Place):

    def __init__(self, name, location, rating, price):
        super().__init__(name, "Cafe", location, rating, price)

# 3. Restaurant Class

class Restaurant(Place):

    def __init__(self, name, location, rating, price):
        super().__init__(name, "Restaurant", location, rating, price)

# 4. Main Application Class

class CampusFinder:

    def __init__(self):

        self.places = [
            Cafe("Study Cafe", "Near Sejong University", 4.7, "₩₩"),
            Cafe("Morning Coffee", "Gunja Station", 4.5, "₩"),
            Cafe("Sweet Bakery", "Near Sejong University", 4.8, "₩₩"),
            Restaurant("Seoul Kitchen", "Gunja Station", 4.5, "₩₩"),
            Restaurant("Pizza House", "Near Sejong University", 4.3, "₩₩₩"),
            Restaurant("Noodle House", "Gunja Station", 4.6, "₩")
        ]

        self.favorites = []

        self.load_data()

    # 5. Display All Places

    def show_places(self):

        print("\n===== ALL PLACES =====")

        for place in self.places:
            print(place.name, "-", place.category,
                  "- Rating:", place.rating)

    # 6. Search Places

    def search_place(self):

        name = input("Enter place name: ").lower()

        found = False

        for place in self.places:

            if name in place.name.lower():
                place.display_info()
                found = True

        if not found:
            print("Place not found.")

    # 7. Filter by Category

    def filter_places(self):

        print("\n1. Cafe")
        print("2. Restaurant")

        choice = input("Choose category: ")

        if choice == "1":
            category = "Cafe"
        elif choice == "2":
            category = "Restaurant"
        else:
            print("Invalid choice.")
            return

        for place in self.places:

            if place.category == category:
                place.display_info()

    # 8. Sort by Rating

    def sort_places(self):

        sorted_places = sorted(
            self.places,
            key=lambda place: place.rating,
            reverse=True
        )

        print("\n===== PLACES BY RATING =====")

        for place in sorted_places:
            print(place.name, "-", place.rating)

    # 9. Add New Place

    def add_place(self):

        print("\n1. Cafe")
        print("2. Restaurant")

        choice = input("Choose type: ")

        name = input("Enter name: ").strip()
        location = input("Enter location: ").strip()

        if not name or not location:
            print("Name and location cannot be empty.")
            return

        try:
            rating = float(input("Enter rating (0-5): "))

            if rating < 0 or rating > 5:
                print("Rating must be between 0 and 5.")
                return

        except ValueError:
            print("Invalid rating.")
            return

        price = input("Enter price (₩, ₩₩, ₩₩₩): ")

        if price not in ["₩", "₩₩", "₩₩₩"]:
            print("Invalid price.")
            return

        if choice == "1":
            new_place = Cafe(name, location, rating, price)

        elif choice == "2":
            new_place = Restaurant(name, location, rating, price)

        else:
            print("Invalid choice.")
            return

        self.places.append(new_place)
        self.save_data()

        print("Place added successfully!")

    # 10. Add to Favorites

    def add_favorite(self):

        name = input("Enter place name: ").lower()

        for place in self.places:

            if place.name.lower() == name:

                if place.name not in self.favorites:
                    self.favorites.append(place.name)
                    self.save_data()
                    print("Added to favorites!")
                else:
                    print("Already in favorites.")

                return

        print("Place not found.")

    # 11. View Favorites

    def show_favorites(self):

        print("\n===== MY FAVORITES =====")

        if len(self.favorites) == 0:
            print("No favorites yet.")
        else:
            for name in self.favorites:
                print("-", name)

    # 12. Save Data to File

    def save_data(self):

        data = {
            "places": [],
            "favorites": self.favorites
        }

        for place in self.places:

            item = {
                "name": place.name,
                "category": place.category,
                "location": place.location,
                "rating": place.rating,
                "price": place.price
            }

            data["places"].append(item)

        try:
            with open("campus_data.json", "w") as file:
                json.dump(data, file, indent=4)

        except OSError:
            print("Error saving data.")

    # 13. Load Data from File

    def load_data(self):

        if not os.path.exists("campus_data.json"):
            return

        try:
            with open("campus_data.json", "r") as file:
                data = json.load(file)

            self.places = []

            for item in data["places"]:

                if item["category"] == "Cafe":

                    place = Cafe(
                        item["name"],
                        item["location"],
                        item["rating"],
                        item["price"]
                    )

                else:

                    place = Restaurant(
                        item["name"],
                        item["location"],
                        item["rating"],
                        item["price"]
                    )

                self.places.append(place)

            self.favorites = data["favorites"]

        except (OSError, ValueError, KeyError, TypeError):
            print("Could not load saved data. Using sample data.")

# 14. Main Menu

def main():

    app = CampusFinder()

    while True:

        print("\n================================")
        print("   CAMPUS CAFE FINDER")
        print("================================")

        print("1. View all places")
        print("2. Search by name")
        print("3. Filter by category")
        print("4. Sort by rating")
        print("5. Add a new place")
        print("6. Add to favorites")
        print("7. View favorites")
        print("0. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            app.show_places()

        elif choice == "2":
            app.search_place()

        elif choice == "3":
            app.filter_places()

        elif choice == "4":
            app.sort_places()

        elif choice == "5":
            app.add_place()

        elif choice == "6":
            app.add_favorite()

        elif choice == "7":
            app.show_favorites()

        elif choice == "0":
            app.save_data()
            print("Thank you for using Campus Cafe Finder!")
            break

        else:
            print("Invalid choice. Try again.")

# 15. Run Program

if __name__ == "__main__":
    main()
