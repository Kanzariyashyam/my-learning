'''class Book:
    

    def __init__(self,title,author,listofreviews,count):
        self.title=title
        self.authoe=author
        self.listofreviews=listofreviews
        self.count=count

    

    def addnewReviews(self,new_listofreviews):
        newreviews=self.listofreviews
        print(newreviews)
        self.count+=new_listofreviews+self.listofreviews
        print(self.count)


    def display(self):
        print("Totale revies=",self.count)
      
        
    
b1=Book("the fun","shyam",2,0)

b1.addnewReviews(5)
b1.display()
'''


class Book:

    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.reviews = []   # empty list

    # add new review
    def add_review(self, review):
        self.reviews.append(review)

    # count reviews
    def count_reviews(self):
        return len(self.reviews)

    # display reviews
    def display_reviews(self):
        print("Total Reviews =", self.count_reviews())
        for r in self.reviews:
            print("-", r)


# object
b1 = Book("The Fun", "Shyam")

# adding reviews
b1.add_review("Good book")
b1.add_review("Nice explanation")

# display
b1.display_reviews()