movies = {
    "Action": ["John Wick", "Avengers", "Batman"],
    "Comedy": ["Mr Bean", "The Mask", "Home Alone"],
    "Drama": ["Titanic", "Forrest Gump", "The Pursuit of Happyness"],
    "Sci-Fi": ["Interstellar", "Inception", "The Matrix"],
    "Horror": ["The Conjuring", "Insidious", "Annabelle"]
}

def show_genres():
    print("\nAvailable Genres:")
    for genre in movies:
        print("-", genre)

def recommend(genre):
    if genre in movies:
        print("\nRecommended Movies:")
        for movie in movies[genre]:
            print("✓", movie)
    else:
        print("Genre not available!")

print("=" * 50)
print("MOVIE RECOMMENDATION SYSTEM")
print("=" * 50)

while True:
    show_genres()

    choice = input("\nEnter Genre: ").title()

    recommend(choice)

    again = input("\nWant another recommendation? (yes/no): ")

    if again.lower() != "yes":
        print("\nThank you for using the Recommendation System!")
        break
