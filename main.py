class Movie:
    def __init__(self, title, director, release_year):
        self.title = title
        self.director = director
        self.release_year = release_year

    def movie(self):
        print(f"Title: {self.title}")
        print(f"Director: {self.director}")
        print(f"Release Year: {self.release_year}")

    def classic(self):
        if self.release_year <= 2005:
            print("This movie is classic.")

        else:
            print("This movie is not classic.")

# Creating an Object
movie1 = Movie("Pirates of Silicon Valley", "Bill Gates", 1995)
movie1.movie()
movie1.classic()

movie2 = Movie("Spider-Man:The Amazing Spiderman", "Marvel", 2005)
movie2.movie()
movie2.classic()

movie3 = Movie("Minecraft","Dan Schneider",2025)
movie3.movie()
movie3.classic()