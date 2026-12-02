""" ApySql -> Another Python SQL    This->database
    Author: Landon Smith
    Date: 12-2-26            """

# aspysql imports
from apysql_table import * # -> databases needs tables

if __name__!="__main__": # Is this imported? If so proceed.

    class apysql_database:
        def __init__(self,name):
            self.name:str = name

            self._tables:list[apysql_table] = []
    


else:raise RuntimeError(f'apysql[{__file__}]: executed as non-module.') # Raise error on non-module execution.