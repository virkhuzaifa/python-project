movies = ["Avatar", "Titanic", "Inception"]


ratings = {
    "Avatar": 9,
    "Titanic": 8,
    "Inception": 10
}
genres = ("Action", "Comedy", "Drama", "Horror", "Sci-Fi")


def menu():
    print("\n===== Movie Collection Manager =====")
    print("1. Add Movie")
    print("2. Delete Movie")
    print("3. Search Movie")
    print("4. Display Movies Alphabetically")
    print("5. Count Movies")
    print("6. Remove Duplicate Movies")
    print("7. Show Genres")
    print("8. Exit")


# -----------------------------
# Main Program
# -----------------------------
while True:

    menu()

    choice = input("Enter Your Choice: ")

    # Add Movie
    if choice == "1":
        movie = input("Enter Movie Name: ").title()
        rating = float(input("Enter Movie Rating (1-10): "))

        movies.append(movie)
        ratings[movie] = rating

        print("Movie Added Successfully!")

   
    elif choice == "2":
        movie = input("Enter Movie Name: ").title()

        if movie in movies:
            movies.remove(movie)
            del ratings[movie]
            print("Movie Deleted Successfully!")
        else:
            print("Movie Not Found!")

    # Search Movie
    elif choice == "3":
        search = input("Enter Movie Name: ").title()

        found = False

        for movie in movies:
            if movie.startswith(search):
                print("\nMovie Found")
                print("Movie :", movie)
                print("Rating:", ratings[movie])
                found = True

        if found == False:
            print("Movie Not Found!")

   
    elif choice == "4":
        movies.sort()

        print("\nMovies (Alphabetical Order):")
        for movie in movies:
            print(movie)

    # Count Movies
    elif choice == "5":
        print("Total Movies =", len(movies))

    # Remove Duplicate Movies
    elif choice == "6":
        movies = list(set(movies))
        print("Duplicate Movies Removed Successfully!")

    
    elif choice == "7":
        print("\nMovie Genres:")
        for genre in genres:
            print(genre)

   
    elif choice == "8":
        print("Thank You!")
        print("Program Closed Successfully.")
        break

    else:
        print("Invalid Choice! Please Try Again.")