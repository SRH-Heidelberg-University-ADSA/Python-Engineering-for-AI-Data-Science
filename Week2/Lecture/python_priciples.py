"""the module must be atomic , the name of the module must allow it do only what is says
looking at the name you can identify what is inside the module"""

"""rule : this module is needed for .... (only one answer)"""
"""(addtionally, and also) breaks the rule"""

""" github_api.py -> db.py : avoid circular dependendies"""
"""github.py -> db.insert_db , db.insert -> github_api.clean_data"""

""" any functions imported eg from db import insert_db 
    inside the db module we define the function insert_db
    inside db there is another function to fetch connection
, _fetch_db_connection (lives only in db.py) : convention , underscore before 
function name"""

"""module dependency pattern with dependency on a third module
# github_data_interface.py
class Github_data():
    def __init__(self, user_id, repo_count):
        self.user_id = user_id
        self.repo_count = repo_count

#github_api_fetch.py
from github_data_interface import Github_data
def fetch_data 
    fetch from github    
    -> object of the Github_data  # parse / new keys
    -> return object

# pipeline.py   
from github_api_fetch import fetch
from github_data_interface import Github_data


result = fetch()
"""

# use linters and formatters for pep 8 style : pep / black formatter

from abc import ABC, abstractmethod


# =============================================================================
# S - Single Responsibility Principle
# A class should have only one reason to change.
# =============================================================================

# BAD: class A handles two unrelated responsibilities
class A:
    def save_to_db(self): pass
    def send_email(self): pass

# GOOD: each class has one responsibility
class A:
    def save_to_db(self): pass

class B:
    def send_email(self): pass


# =============================================================================
# O - Open/Closed Principle
# Open for extension, closed for modification.
# =============================================================================

# BAD: adding a new discount type requires editing class A
class A:
    def apply_discount(self, discount_type): pass  # grows with if/elif every time

# GOOD: extend by adding a new class, never editing A
class A(ABC):
    @abstractmethod
    def apply_discount(self): pass

class B(A):
    def apply_discount(self): pass  # student discount

class C(A):
    def apply_discount(self): pass  # senior discount


# =============================================================================
# L - Liskov Substitution Principle
# Subclasses must be usable in place of their parent without surprises.
# =============================================================================

# BAD: class B breaks the contract of class A
class A:
    def write(self): pass

class B(A):
    def write(self): raise NotImplementedError  # caller expected write() to work

# GOOD: class B only inherits what it can fully honour
class A(ABC):
    @abstractmethod
    def read(self): pass

class B(A):
    def read(self): pass   # read-write file
    def write(self): pass

class C(A):
    def read(self): pass   # read-only file — never promised write()


# =============================================================================
# I - Interface Segregation Principle
# Don't force classes to implement methods they don't need.
# =============================================================================

# BAD: class B is forced to implement eat() even though it doesn't need it
class A(ABC):
    @abstractmethod
    def work(self): pass
    @abstractmethod
    def eat(self): pass

class B(A):
    def work(self): pass
    def eat(self): raise NotImplementedError  # makes no sense for a robot

# GOOD: split into focused interfaces; each class only takes what it needs
class A(ABC):
    @abstractmethod
    def work(self): pass

class B(ABC):
    @abstractmethod
    def eat(self): pass

class C(A, B):
    def work(self): pass   # human: works and eats
    def eat(self): pass

class D(A):
    def work(self): pass   # robot: only works


# =============================================================================
# D - Dependency Inversion Principle
# Depend on abstractions, not concrete implementations.
# =============================================================================

# BAD: class A is hard-coded to a concrete class B
class B:
    def fetch(self): pass  # MySQL only

class A:
    def __init__(self):
        self.db = B()       # tightly coupled — swapping DB means editing A
    def generate(self): pass

# GOOD: class A depends on an abstraction; any implementation can be injected
class A(ABC):
    @abstractmethod
    def fetch(self): pass

class B(A):
    def fetch(self): pass   # MySQL

class C(A):
    def fetch(self): pass   # Postgres

class D:
    def __init__(self, db: A):  # depends on abstraction, not a concrete class
        self.db = db
    def generate(self): pass
