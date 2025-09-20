def manage_movies():
    """
    Manages a list of favorite movies, allowing users to add, remove, and view the list.
    """
    my_movies = ["Money Heist", "Last Ship", "Last Kingdom","Prison Break"]
    while True:
        print("\nMy current favorite movies:")
        for i, movie in enumerate(my_movies):
            print(f"{i + 1}. {movie.title()}")   
        print("\nWhat would you like to do?")
        print("1. Add a new movie")
        print("2. Remove a movie")
        print("3. Print the final list and exit")
        try:
            choice = int(input("Enter your choice (1, 2, or 3): "))
            if choice == 1:
                new_movie = input("Enter the title of the movie you want to add: ").lower()
                my_movies.append(new_movie)
                print(f"'{new_movie.title()}' has been added.")   
            elif choice == 2:
                try:
                    remove_index = int(input("Enter the number of the movie you want to remove: ")) - 1
                    if 0 <= remove_index < len(my_movies):
                        removed_movie = my_movies.pop(remove_index)
                        print(f"'{removed_movie.title()}' has been removed.")
                    else:
                        print("Invalid number. Please try again.")
                except ValueError:
                    print("Invalid input. Please enter a number.")
            elif choice == 3:
                my_movies.sort()
                print("\nHere is your final, sorted list of movies:")
                for movie in my_movies:
                    print(f"- {movie.title()}")
                break     
            else:
                print("Invalid choice. Please enter 1, 2, or 3.")     
        except ValueError:
            print("Invalid input. Please enter a number corresponding to your choice.")
manage_movies()