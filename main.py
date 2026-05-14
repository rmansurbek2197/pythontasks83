class Hotel:
    def __init__(self, name, location, rating, price):
        self.name = name
        self.location = location
        self.rating = rating
        self.price = price

class HotelRecommender:
    def __init__(self):
        self.hotels = []

    def add_hotel(self, hotel):
        self.hotels.append(hotel)

    def recommend_hotels(self, location, budget):
        recommended_hotels = [hotel for hotel in self.hotels if hotel.location == location and hotel.price <= budget]
        return recommended_hotels

    def sort_hotels_by_rating(self, hotels):
        return sorted(hotels, key=lambda x: x.rating, reverse=True)

    def search_hotels(self, name):
        for hotel in self.hotels:
            if hotel.name == name:
                return hotel
        return None

class User:
    def __init__(self, name, budget):
        self.name = name
        self.budget = budget

    def get_recommended_hotels(self, recommender, location):
        return recommender.recommend_hotels(location, self.budget)

def main():
    recommender = HotelRecommender()
    hotel1 = Hotel("Hotel1", "NYC", 4.5, 200)
    hotel2 = Hotel("Hotel2", "NYC", 4.0, 150)
    hotel3 = Hotel("Hotel3", "LA", 4.8, 250)
    recommender.add_hotel(hotel1)
    recommender.add_hotel(hotel2)
    recommender.add_hotel(hotel3)

    user1 = User("User1", 200)
    recommended_hotels = user1.get_recommended_hotels(recommender, "NYC")
    sorted_hotels = recommender.sort_hotels_by_rating(recommended_hotels)
    for hotel in sorted_hotels:
        print(f"Hotel: {hotel.name}, Rating: {hotel.rating}, Price: {hotel.price}")

    hotel = recommender.search_hotels("Hotel1")
    if hotel:
        print(f"Hotel found: {hotel.name}, Location: {hotel.location}, Rating: {hotel.rating}, Price: {hotel.price}")
    else:
        print("Hotel not found")

    user2 = User("User2", 300)
    recommended_hotels = user2.get_recommended_hotels(recommender, "LA")
    for hotel in recommended_hotels:
        print(f"Hotel: {hotel.name}, Rating: {hotel.rating}, Price: {hotel.price}")

if __name__ == "__main__":
    main()