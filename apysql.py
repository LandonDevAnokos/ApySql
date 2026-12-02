""" ApySql -> Another Python SQL    This->base
    Author: Landon Smith
    Date: 12-2-26            """


# aspysql imports
from apysql_database import * # -> base needs databases

if __name__!="__main__": # Is this imported? If so proceed.




    class apysql_base:   # Basically our SQL server

        def __init__(self):

            self._databases:list[apysql_database] = []

            self._activeCommand:str = ""    # Empty default
            self._anyErrs:bool      = False # False default
            self._errType:str       = "ERR" # ERR default



            self._databaseKey:bool = False



            # Hold our basic commands
            self._bcommands = ["select","insert","update",
                               "delete","create","alter",
                               "drop","truncate","replace",
                               "merge","use","with",
                               "values","table","rename"]


            self._pcommands = ["exec","execute","call",
                              "declare","prepare","deallocate",
                              "open","close","fetch",
                              "move","do","if",
                              "while","loop","repeat",
                              "return","break","continue",
                              "leave","iterate","goto",
                              "print","throw","raiseerror",
                              "signal","resignal","waitfor",
                              "get","perform"]


        def create_database(self,name:str):
            self._databases.append(apysql_database(name))

            


        """ query  -> apysql_base
            in     -> givenQuery:str
            out    -> err,succ(Dependent)

            desc: Input SQL query processed
            through this.
        """
        def query(self,givenQuery:str):

            CommandBuffer:list = []

            # Landon 12-2-26     THIS AREA
            # Currently figuring out interpreter function
            # Noticed pattern like a emulated CPU.
            # We have things like 'IF NOT EXISTS' which is consistant.
            # This could be tied to something like
            # if not exists:
            #   create database *name*
            # Only issue is SQL is fowards. SO it goes like
            # create database *name*:
            #   if not exists
            # Maybe create in interpreter where it reorganizes whole sql query.
            # So user inputs "CREATE DATABASE IF NOT EXISTS MyFinancials"
            # and interpreter first parses it and outputs
            # if MyFinanicals not in databases:
            #   create database *name*
            # This would make it so much easier to deal with SQL's command first thing.

            # Everything below is testing code. Non-functional or issues.

            givenQuery=givenQuery.split()


            """
            for i in range(len(givenQuery)):
                match givenQuery[i].lower():
                    case "create":
                        if givenQuery[i+1].lower() == "database" and givenQuery[i+2].strip(';').lower() not in self._pcommands:
                            self.create_database(givenQuery[i+2].strip(';'));print(f'CREATED DATABASE {givenQuery[i+2].strip(';')} SUCCESSFULLY.') # CREATE DATABASE NAME;
                        elif givenQuery[i+1].lower() == "database" and givenQuery[i+2].lower() in self._pcommands:
                            if givenQuery[i+2].lower == "if" and givenQuery[i+3].lower == "not" and givenQuery[i+4].lower == "exists":
            """
                                
                













            if self._anyErrs: return self._errType
            else: return "GOOD"







            


else:raise RuntimeError(f'apysql[{__file__}]: executed as non-module.') # Raise error on non-module execution.