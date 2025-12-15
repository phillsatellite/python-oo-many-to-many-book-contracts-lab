class Author:
    all = []

    def __init__(self, name):
        self.name = name
        Author.all.append(self)

    #Return a list of related contracts
    def contracts(self):
        return [contract for contract in Contract.all if 
                contract.author == self]
    
    #Return a list of related books 
    def books(self):
        return [contract.book for contract in Contract.all if
                contract.author == self]
    
    #Create and return a new contract object between author and specified book w/ date/royalties
    def sign_contract(self, book, date, royalties):
        return Contract(self, book, date, royalties)
    
    #Return total amount of royalties that author has earned from all contracts
    def total_royalties(self):
        return sum(contract.royalties for contract in Contract.all if
                contract.author == self)


class Book:
    all = []

    def __init__(self, title):
        self.title = title
        Book.all.append(self)

    #Should return a list of related contracts
    #Loops through contracts in Contract.all if book matches returns all contracts for that book
    def contracts(self):
        return [contract for contract in Contract.all if 
                    contract.book == self]
    
    #Returns a list of authors using Contract class as intermediary
    #Loops through contracts in Contract.all if book matches display related authors
    def authors(self):
        return [contract.author for contract in Contract.all if 
                contract.book == self]


class Contract:
    all = []

    def __init__(self, author, book, date, royalties):
        self.author = author
        self.book = book
        self.date = date
        self.royalties = royalties
        Contract.all.append(self)

    @property
    def author(self):
        return self._author
    
    @author.setter
    def author(self, value):
        if not isinstance(value, Author):
            raise Exception("author must be an Author instance")
        self._author = value

    @property
    def book(self):
        return self._book
    
    @book.setter
    def book(self, value):
        if not isinstance(value, Book):
            raise Exception("book must be a Book instance")
        self._book = value

    @property
    def date(self):
        return self._date
    
    @date.setter
    def date(self, value):
        if not isinstance(value, str):
            raise Exception("date must be a string")
        self._date = value

    @property 
    def royalties(self):
        return self._royalties
    
    @royalties.setter
    def royalties(self, value):
        if not isinstance(value, int):
            raise Exception("royalties must be an int")
        self._royalties = value

    #Return all contracts with matching dates
    @classmethod
    def contracts_by_date(cls, date):
        return [contract for contract in cls.all 
                if contract.date == date]