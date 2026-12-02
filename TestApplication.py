""" ApySql -> Another Python SQL    This->test
    Author: Landon Smith
    Date: 12-2-26            """

from apysql import apysql_base

def main():


    SQL_SERVER = apysql_base()


    print(f'TEST SQL: {SQL_SERVER.query("CREATE DATABASE IF NOT EXISTS Financial_2026;")}')



if __name__=="__main__":main()
else:raise RuntimeError(f'TestApplication[{__file__}]: Executed as module.')