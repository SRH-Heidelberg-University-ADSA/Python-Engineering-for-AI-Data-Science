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


class A(ABC):
    def __init__(self, value):
        self.value = value

    @abstractmethod
    def my_a_func(self):
        None


class B(A):
    def __init__(self, value=None):
        self.value = value

    def my_a_func(self):
        print("b is defining its func")


obj = B()
obj.my_a_func()
