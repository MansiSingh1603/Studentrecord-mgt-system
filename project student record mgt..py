
def main():
    print("""********'Welcome to student record system'********
            Choose What Do You Want To Do:
                1. ADD A STUDENT RECORD
                2. UPDATE A STUDENT RECORD
                3. DELETE STUDENT RECORD
                4. SEARCH A RECORD
                5. SHOW THE WHOLE RECORD
                6. CUSTOM QUERY
                7. EXIT""")

    choice=int(input("enter what do u want to do[choose btw 1,2,3,4,5,6,7]"))

    if choice==1:
        add()
    elif choice==2:
        update()
    elif choice==3:
        delete()
    elif choice==4:
        search()
    elif choice==5:
        show()
    elif choice==6:
        custom()
    elif choice==7:
        exit()
    else:
        print("INVALID CHOICE: ENTER BTW (1,2,3,4,5,6,7)")
        main()




def add():

    import sqlite3
    
    db=sqlite3.connect('studentrecord.db')
    cursor=db.cursor()
    

    ask=int(input("ENTER HOW MANY RECORDS DO YOU WANT TO ADD? ~ "))
    for i in range(ask):
        adm=int(input("ENTER ADMNO:"))
        nm=input("ENTER NAME:")
        cl=int(input("ENTER CLASS:"))
        sec=input("ENTER SECTION:")
        fee=int(input("ENTER FEESPAID:"))
        fee2=int(input("ENTER FEESDUE:"))

        cursor.execute(f'insert into students (admno,name,clas,sec,feespaid,feesdue) values (?,?,?,?,?,?)',
                       (adm,nm,cl,sec,fee,fee2))

    
    print(ask,"ROWS INSERTED SUCCESSFULLY")
    db.commit()
    cursor.close()
    

    input('PRESS ANY KEY TO CONTINUE:')
    main()


def show():
    import sqlite3
    import pandas as pd
    db=sqlite3.connect('studentrecord.db')
    cursor=db.cursor()

    cursor.execute('select * from students')
    data=cursor.fetchall()
    df=pd.DataFrame(data,columns=['admno','name','clas','sec','previousper','extracuri','feespaid','feesdue'])
    print(df)
    cursor.close()
    input('PRESS ANY KEY TO CONTINUE:')
    main()

def update():
    import sqlite3
    
    db=sqlite3.connect('studentrecord.db')
    cursor=db.cursor()

    admn=int(input("ENTER THE ADMNO. OF STUDENT RECORD WHICH IS TO BE UPDATED: "))
    ask=list(input("ENTER WHAT DO YOU WANT TO UPDATE(ADMNO,NAME,CLAS,SEC,PREVIOUSPER,EXTRACURI,FEESPAID,FEESDUE): ").split())

    ans=list(input("ENTER YOUR UPDATED INFO: ").split())

    
    
    cursor.execute('select * from students where admno=?',(admn,))
    data=cursor.fetchall()
    if len(data)!=1:
        print("ADMNO NOT FOUND IN DATA!!")
        update()

    col=['admno', 'name', 'clas', 'sec', 'previousper', 'extracuri', 'feespaid', 'feesdue']
    
    if len(ask)==len(ans):
        for i in range(len(ask)):
            if ask[i] in col:
                cursor.execute(f'update students set {ask[i]}=? where admno=?',(ans[i],admn))
                print('yes')
    else:
        print("AMOUNT OF COLUMNS DOESNT MATCH THE AMT. OF VALUES")
                    
        
    db.commit()
    print("ROWS UPDATED SUCCESSFULLY")
    cursor.close()
    

    input('PRESS ANY KEY TO CONTINUE:')
    main()


def delete():
    import sqlite3
    
    db=sqlite3.connect('studentrecord.db')
    cursor=db.cursor()

    ask= int(input("ENTER HOW MANY RECORDS YOU WANT TO DELETE"))
    lis=[]
    for i in range(ask):
        admn=int(input("ENTER THE ADMNO. OF THE RECORD THAT MUST BE DELETED:[one at a time plz :)"))
        lis.append(admn)

    print("ARE U SURE U WANT TO DELETE THESE:",lis)
    a=input("enter yes or no:")
    
    if a=='yes':
        for i in lis:
            cursor.execute('select admno from students where admno=?',(i,))
            data=cursor.fetchall()
            if len(data)==1:
                cursor.execute('delete from students where admno=?',(i,))
            else:
                print("NO DATA LIKE SUCH FOUND!!")
                delete()
    if a=='no':
        print('be careful next time!')
        main()

    db.commit()
    print(ask,"ROWS DELETED SUCCESSFULY")
    cursor.close()

    input('PRESS ANY KEY TO CONTINUE:')
    main()


def search():
    import sqlite3
    import pandas as pd
    
    db=sqlite3.connect('studentrecord.db')
    cursor=db.cursor()


    lis=list(map(int,input("ENTER ADMNOS. seperated with a space :)").split()))
    print(lis)


    placeholders=','.join(['?']*len(lis))
    query=f'select * from students where admno in ({placeholders})'
    cursor.execute(query,lis)
    data= cursor.fetchall()

    if data:
        df = pd.DataFrame(data, columns=['admno', 'name', 'clas', 'sec', 'previousper', 'extracuri', 'feespaid', 'feesdue'])
        print(df)

    else:
        print("NO SUCH DATA FOUND!!")
        search()
    
    cursor.close()

    input('PRESS ANY KEY TO CONTINUE:')
    main()

def custom():
    import sqlite3
    
    db=sqlite3.connect('studentrecord.db')
    cursor=db.cursor()

    print("HOPE YOU HAVE SOME KNOWLEDGE ABOUT SQL QUERIES!!")
    query=input("ENTER YOUR CUSTOM QUERY:")

    print("ARE YOU SURE ABOUT EXECUTING IT??")
    b=input("say yes or no:")
    try:
        if b.lower()=='yes':
            cursor.execute(query)
            print('DO YOU WANT TO SEE UR CHANGES?YES/NO')
            c=input()
            if c.lower()=='yes':
                show()
            
            print("QUERY EXECUTED SUCCESSFULLY!!")
            
        else:
            print("okay then going back to the main menu!")
            main()
    except Exception as e:
        print("OOPS!!ERROR IN YOUR QUERY,TRY AGAIN:")
        print(e)
        custom()
        

    db.commit()
    cursor.close()
    
    input('PRESS ANY KEY TO CONTINUE:')
    main()

    
    
while True:

    entry=input("ENTER PASSKEY:")
    if entry=='1112':
        
        import sqlite3
        db=sqlite3.connect('studentrecord.db')
        cursor=db.cursor()
        
        
        cursor.execute('''create table if not exists students(admno integer primary key,
                       name text not null,
                       clas integer not null,
                       sec text not null,
                       previousper integer,
                       extracuri text,
                       feespaid integer,
                       feesdue integer)''')
        cursor.execute('select * from students')
        rw =cursor.fetchall()
        rw1=len(rw)
        if rw==0:
            cursor.execute(f'insert into students values(?,?,?,?,?,?,?,?),(?,?,?,?,?,?,?,?)',(1001,'mansi',12,'A',72,'dancing',0,12000),(1002,'arnav',12,'A',34,'baseball',0,12000))
        
        db.commit()
        cursor.close()
        main()
        break

    else:
        print("WRONG PASSWORD: DO YOU WANT TO TRY AGAIN YES/NO?")
        tr=input().strip().lower()
        if tr=='no':
            break
        elif tr=='yes':
            continue
        else:
            print("wrong option ENTER YES/NO:")
            tr=input().strip().lower()
            if tr=='no':
                break
            elif tr=='yes':
                continue
