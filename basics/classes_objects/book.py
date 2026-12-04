class Book:
    def __init__(self, title, author, review):
        self.title = title
        self.author = author
        self.reviews = [review]

    def add_review(self):
        review = input("Enter your review: ")
        if not review.strip():
            print("Review can't be empty")
        else:
            self.reviews.append(review)
            print("Your review has been added")

    def show_reviews(self):
        for i, r in enumerate(self.reviews, 1):
            print(f"{i}. {r}")


book1 = Book("Math", "RS Agarwal", "Good book")
# book1.add_review()
# book1.add_review()
book1.show_reviews()