""" ApySql -> Another Python SQL    This->table
    Author: Landon Smith
    Date: 12-2-26            """

from apysql_row import *

if __name__!="__main__": # Is this imported? If so proceed.

    class apysql_table:
        def __init__(self):
            self.name:str = ""

            self._rows:list[apysql_row] = []


            
    


else:raise RuntimeError(f'apysql[{__file__}]: executed as non-module.') # Raise error on non-module execution.