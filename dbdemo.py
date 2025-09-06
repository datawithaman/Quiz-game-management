import sqlite3 as db
conn=db.connect('ems.db')
cur=conn.cursor()

def creaateTable():
    qury ="""
     create table if not exists employee(
     eid  int (4)primary key , ename varchar(30),salary decimal(8,2),did int (3)
     )"""
    cur.execute(qury)

    def inserRecord():
        eid =input("enter eid")
        ename = input("enter ename")
        email =input("enter email")
        salary =input("enter salary")
        did =input("enter did")
        qury = f'''insert into employee values({eid},'{ename}','{email}',{sal},{did})'''
        cur.execute(qury)
        conn.commit()
