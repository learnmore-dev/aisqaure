import pandas as pd

print("WELCOME TO SMART MULTI SERVICE PLATFORM ")
print("PRESS ENTER TO FILL YOUR DETAILS ")

name=input("ENTER YOUR NAME: ")
role=input("ENTER IF YOU ARE A CUSTOMER, BUSINESS ADMINISTRATION OR SUPER ADMINISTRATION: ")

def password_user(password):
    
    special_char="!@#$%^&*+_-=[]{};<>/"
    for i in password:
        if i.isupper():
            uppercase=True
        elif i.islower():
            lowercase=True
        elif i.isdigit():
            digit=True
        elif i in special_char:
            special=True 
        else:
            print("password must contain min 8 character,one uppercase, one lowercase,one digit,one special character")
    if len(password)<8:
        print("ENTER MINIMUM 8 CHARACTERS IN PASSWORD ")
    elif uppercase and lowercase and digit and special:
        print("strong password")
    else:
        print("weak password")
def user_id(id):
#id=input("ENTER YOUR EMAIL ID: ")
    print(id)

if role=="CUSTOMER":
    LOGIN_DETAILS=input("PRESS 0 IF ALREADY A EXISTING USER \n PRESS 1 TO CREATE NEW ACCOUNT: ")

    if LOGIN_DETAILS=="0":
        id=input("ENTER USER EMAIL ID: ")
        user_id(id)
        password=input("CREATE A PASSWORD: ")
        pass_word=input("PRESS ENTER TO ENTER YOUR PASSWORD \n PRESS 1 TO FORGOT PASSWORD: ")

        if pass_word=="1":
            password_user(password)
            
        else:
            print("ENTER YOUR PASSWORD: ")

    else:
        id=input("ENTER USER EMAIL ID: ")
        user_id(id)
        password=input("CREATE A PASSWORD: ")
        password_user(password)

    def manage_profile(name,user_id,password):
        print("USER NAME: ",name)
        id=input("ENTER YOUR CURRENT USER EMAIL ID: ")
       # user_id(id)      
        print("USER EMAIL ID IS: ", id)
        n_new=input("PRESS ENTER TO CONTINUE OR PRESS 1 TO CHANGE USER NAME \n PRESS ENTER TO CONTINUE OR PRESS 2 TO CHANGE USER EMAIL ID: \n PRESS ENTER 3 IF YOU WANT TO CHANGE YOUR PASSWORD: ")
        if n_new=="1":
            new_name=input("ENTER YOUR NEW NAME: ")
            name=new_name
            print("NEW USER NAME IS: ", name)  
        elif n_new=="2":
            new_user_id=input("ENTER NEW EMAIL ID: ")
            id=new_user_id
            print("NEW USER EMAIL ID IS: ", id)
        elif n_new=="3":
            new_password =input("ENTER YOUR NEW PASSWORD ")
            password.replace(new_password)
            password_user()
        else:
            pass

    manage_profile(name,user_id,password)

    def service():
        print("SERVICES AVAILABLE ARE: \n 1. HOSPITAL SERVICES, \n 2.RESTAURANT SERVICES,\n 3.COLLEGE SERVICES \n 4.TRANSPORTATION SERVICES" )
       # services=input("ENTER SERVICE YOU WANT TO AVAIL: ")

        
        print("LOCATION AVAILABLE ARE WHITEFIELD, MG ROAD, JP NAGAR, BTM LAYOUT AND SHIVAJINAGAR ")
        location=input("ENTER YOUR LOCATION: ")
        date=input("enter date for your booking ")
        
        user_services=input("PRESS 1 FOR HOSPITAL SERVICES \n PRESS 2 FOR RESTAURANT SERVIES \n PRESS 3 FOR COLLEGE SERVICES \n PRESS 4 FOR TRANSPORTATIO SERVICES: ")
        if user_services=="1":
                print("HOSPITALS NEAR YOUR LOCATIONS ARE APOLLO HOSPITAL, MAX HOSPITAL, FORTIS HOSPITAL AND ASHA HOSPITAL")
                print("BRANCHES :\n APOLLO HOSPITAL = 2 BRANCHES IN WHITEFIELD, 1 BRANCH IN MG ROAD AND  2 BRANCHES IN BTM LAYOUT \n MAX HOSPITAL = 1 BRANCH IN WHITEFIELD, 2 BRANCHES IN SHIVAJINAGAR AND 1 BRANCH IN JP NAGAR \n FORTIS HOSPITAL = 1 BRANCH IN JP NAGAR, 2 BRANCHES IN SHIVAJINAGAR \n ASHA HOSPITAL = 1 BRANCH IN BTM LAYOUT, 2 BRANCHES IN MG ROAD AND 1 BRANCH IN JP NAGAR")
                ser_vice=input("PRESS 0 TO GET EMERGENCY NUMBER \n PRESS 1 TO GET RECEPTION CONTACT DETAILS FOR APPOINTMENT \n PRESS 3 TO GET PHARMACY CONTACT DETAILS: ")
                if ser_vice=="0":
                    print("APOLLO EMERGENCY NUMBER : 100 \n MAX EMERGENCY NUMBER :101 \n FORTIS HOSPITAL NUMBER : 102 \n ASHA HOSPITAL : 103")
                elif ser_vice =="1":
                    print("APOLLO RECEPTION NUMBER : 199-000-111\n MAX HOSPITAL RECEPTION NUMBER : 222-222-242 \n FORTIS HOSPITAL RECEPTION NUMBER IS : 234-234-278 \n ASHA HOSPITAL RECEPTION NUMBER : 555-345-888")
                elif ser_vice=="2":
                    print("APOLLO HOSPITAL PHARMACY: 111-111-123 \n MAX PHARMACY HOSPITAL PHARMACY: 123-789-777 \n FORTIS HOSPITAL PHARMACY: 123-777-090 \n ASHA HOSPITAL PHARMACY: 121-444-499 ")
                else:
                    quit

                booking=input("PRESS 1 TO BOOK YOUR APPOINTMENT")
                if booking=="1":
                    print("APPOINTMENT FEES \n APOLLO HOSPITAL =800, \n MAX HOSPITAL 900 \n FORTIS HOSPITAL =500 \n ASHA HOSPITAL =300")
                    hos_pital=input("ENTER HOSPITAL NAME:")
                    if hos_pital=="APOLLO":
                        print("YOUR APPOINTMENT CHARGES ARE = 800 + 18%GST")
                        print("YOUR TOTAL IS" ,800*1.18)
                        press=input("press 1 to make payment and 0 to return")
                        if press =="1":
                            print("MAKE PAYMENT NOW: ")
                        else:
                            return
                    elif hos_pital=="MAX":
                        print("YOUR APPOINTMENT CHARGES ARE = 900 + 18%GST")
                        print("YOUR TOTAL IS" ,900*1.18)
                        press=input("press 1 to make payment and 0 to return")
                        if press =="1":
                            print("MAKE PAYMENT NOW: ")
                        else:
                            return
                    elif hos_pital=="FORTIS":
                        print("YOUR APPOINTMENT CHARGES ARE = 500 + 18%GST")
                        print("YOUR TOTAL IS" ,500*1.18)
                        press=input("press 1 to make payment and 0 to return")
                        if press =="1":
                            print("MAKE PAYMENT NOW: ")
                        else:
                            return
                    elif hos_pital=="ASHA":
                        print("YOUR APPOINTMENT CHARGES ARE = 300 + 18%GST")
                        print("YOUR TOTAL IS" ,300*1.18)
                        press=input("press 1 to make payment and 0 to return")
                        if press =="1":
                            print("MAKE PAYMENT NOW: ")
                        else:
                            return
                else:
                    return()
                mnge=input("PRESS 0 TO CONTINUE, 1 TO CANCEL BOOKING AND 2 TO RESCHEDULE")
                if mnge=="0":
                    pass
                elif mnge=="1":
                    del(booking)
                elif mnge=="2":
                    new_date=input("enter new date")
                    date=new_date
                    print("YOUR NEW BOOKING IS ON :", date)



        elif user_services=="2":
                print("RESTAURANTS AVAILABE NEAR YOUR PLACES ARE ASHA TIFFINS, SANTUSTI, CHAK LE INDIA, PASSPORT TO BANGKOK")
                print("BRANCHES AVAILABLE \n ASHA TIFFINS = 1 BRANCH IN WHITELFILED, 2 BRANCHES IN JP NAGAR, 2 BRANCHES IN BTM LAYOUT \n SANTUSTI = 2 BRANCHES IN WHITEFIELD, 2 BRANCHES IN SHIVAJINAGAR, 2 BRANCHES IN BTM LAYOUT \n CHAK LE INDIA= 1 BRANCH IN JP NAGAR, 1 BRANCH IN WHITEFIELD AND 2 BRANCHES IN MG ROAD \n PASSPORT TO BANGKOK = 2 BRANCHES IN BTM LAYOUT, 1 BRANCH IN WHITEFIELD AND 3 BRANCHES IN SHIVAJINAGAR")
                ser_vice=input("PRESS 1 TO CHECK DINE IN SERVICES AVAILABLE AND PRESS 2 TO CHECK TAKE AWAY SERVICES AVAILABLE")
                if ser_vice=="1":
                    print("ONLY ASHA TIFFINS AND SANTUSTI HAVE DINE IN SERVICES ")
                else:
                    print("ONLY CHAK LE INDIA AND PASSPORT TO BANGKOK HAVE TAKE AWAY SERVICES ")
                booking=input("PRESS 1 TO BOOK YOUR APPOINTMENT")
                if booking=="1":
                    print("RESERVATION FEES \n ASHA TIFFINS =100, \n SANTUTSTI =100 ")
                    RESTAURANT=input("ENTER RESTAURANT NAME:")
                    if RESTAURANT=="ASHA TIFFINS":
                        print("YOUR APPOINTMENT CHARGES ARE = 100 + 18%GST")
                        print("YOUR TOTAL IS" ,100*1.18)
                        press=input("press 1 to make payment and 0 to return ")
                        if press =="1":
                            print("MAKE PAYMENT NOW: ")
                        else:
                            return
                        mnge=input("PRESS 0 TO CONTINUE, 1 TO CANCEL BOOKING AND 2 TO RESCHEDULE ")
                        if mnge=="0":
                            pass
                        elif mnge=="1":
                            del(booking)
                        elif mnge=="2":
                            new_date=input("enter new date")
                            date=new_date
                            print("YOUR NEW BOOKING IS ON :", date)

                    elif RESTAURANT=="SANTUSTI":
                        print("YOUR APPOINTMENT CHARGES ARE = 100 + 18%GST")
                        print("YOUR TOTAL IS" ,100*1.18)
                        press=input("press 1 to make payment and 0 to return ")
                        if press =="1":
                            print("MAKE PAYMENT NOW: ")
                        else:
                            return
                        mnge=input("PRESS 0 TO CONTINUE, 1 TO CANCEL BOOKING AND 2 TO RESCHEDULE ")
                        if mnge=="0":
                            pass
                        elif mnge=="1":
                            del(booking)
                        elif mnge=="2":
                            new_date=input("enter new date")
                            date=new_date
                            print("YOUR NEW BOOKING IS ON :", date)
                    else:
                        return()
                
                

        elif user_services=="3":
                print("COLLEGES AVAILABLE NEAR YOU ARE PRESIDENCY COLLEGE AND CHRIST UNIVERSITY ")
                print("LOCATION \n PRESIDENCY COLLEGE : WHITEFIELD \n CHRIST UNIVERSITY : BTM LAYOUT")
                ser_vice=input("PRESS 1 TO CHECK ONLINE CLASSES FACILITIES \n PRESS 2 TO CHECK CLASSROOM FACILITIES")
                if ser_vice=="1":
                    print("CHRIST UNIVERSITY = ONLINE CLASSES FACILITY ( AVAILABLE) AND CLASSROOM FACILITIES ALSO AVAILABLE ")
                else:
                    print("PRESIDENCY COLLEGE = ONLINE CLASSES FACILITY (NOT AVAILABE) AND CLASSROOM FACILITIES ONLY")
                seat=input("PRESS 1 TO CHOOSE ONLINE CLASSES AND 0 FOR CLASSROOM FACILITES: ")
                if seat=="1":
                    print("YOUR SEAT BOOKING CHARGES ARE :", 1000*1.18)
                    press=input("press 1 to make payment and 0 to return")
                    if press =="1":
                        print("MAKE PAYMENT NOW: ")
                    else:
                        return
                    mnge=input("PRESS 0 TO CONTINUE, 1 TO CANCEL BOOKING AND 2 TO RESCHEDULE")
                    if mnge=="0":
                        pass
                    elif mnge=="1":
                        del(booking)
                    elif mnge=="2":
                        new_date=input("enter new date")
                        date=new_date
                        print("YOUR NEW BOOKING IS ON :", date)
                else:
                    print("YOUR SEAT BOOKING CHARGES ARE :", 800*1.18)
                    press=input("press 1 to make payment and 0 to return")
                    if press =="1":
                        print("MAKE PAYMENT NOW: ")
                    else:
                        return
                    mnge=input("PRESS 0 TO CONTINUE, 1 TO CANCEL BOOKING AND 2 TO RESCHEDULE")
                    if mnge=="0":
                        pass
                    elif mnge=="1":
                        del(booking)
                    elif mnge=="2":
                        new_date=input("enter new date")
                        date=new_date
                        print("YOUR NEW BOOKING IS ON :", date)

        elif user_services=="4":
                print("TRANSPORTATION FACILITIES AVAILABLE NEAR YOUR AREA ARE BUS AND CAB \n DESTINATIONS AVAILABLE ARE MYSORE,CHENNAI, HYDERABAD")
               # print("BUS FACILITES = PRIYA TRAVELS, MANU TRAVELS, VANDE BUS \n CAB FACILITES = UBER, OLA, RAPIDO \n BIKES = EZEEPIZEE, RAPIDO, BIKIES")
                dest-=input("ENTER YOUR DESTINATION")
                if dest=="MYSORE":
                    print("BUS SERVICES COST = 1000 PER PERSON \n CAB SERVICES COST =1500")
                    press=input("press 1 to make payment and 0 to return")
                    if press =="1":
                        print("MAKE PAYMENT NOW: ")
                    else:
                        return
                elif dest =="CHENNAI":
                    print("BUS SERVICES COST = 2000 PER PERSON \n CAB SERVICES COST =3500")
                    press=input("press 1 to make payment and 0 to return")
                    if press =="1":
                        print("MAKE PAYMENT NOW: ")
                    else:
                        return
                    mnge=input("PRESS 0 TO CONTINUE, 1 TO CANCEL BOOKING AND 2 TO RESCHEDULE")
                    if mnge=="0":
                        pass
                    elif mnge=="1":
                        del(booking)
                    elif mnge=="2":
                        new_date=input("enter new date")
                        date=new_date
                        print("YOUR NEW BOOKING IS ON :", date)
                elif dest=="HYDERABAD":
                    print("BUS SERVICES COST = 1500 PER PERSON \n CAB SERVICES COST =2500")
                    press=input("press 1 to make payment and 0 to return")
                    if press =="1":
                        print("MAKE PAYMENT NOW: ")
                    else:
                        return
                    mnge=input("PRESS 0 TO CONTINUE, 1 TO CANCEL BOOKING AND 2 TO RESCHEDULE")
                    if mnge=="0":
                        pass
                    elif mnge=="1":
                        del(booking)
                    elif mnge=="2":
                        new_date=input("enter new date")
                        date=new_date
                        print("YOUR NEW BOOKING IS ON :", date)
                else:
                    return()
            


        else:
            quit

        print(location)
        print(date)
        print(user_services)
    service()

elif role=="BUSINESS ADMINISTRATION":
    print("ENTER BUSINESS SERVICES AS HOSPITAL,RESTAURANT,COLLEGE,TRANSPORTATION ")
    name=input("ENTER YOUR BUSINESS TYPE ")
    class details:
        description=input("ENTER DESCRIPTION OF YOUR BUSINESS: ")
        contact=input("ENTER YOUR CONTACT DETAILS: ")
        branches=input("ENTER HOW MANY OUTLETS YOUR HAVE: ")
        city=input("ENTER YOUR CITY: ")
        area=input("ENTER YOUR AREA (LOCALITY): ")
        address=input("ENTER YOUR COMPLETE ADDRESS")
        duration=input("ENTER DURATION OF YOUR BUSINESS(TIMINGS): ")
        price=input("ENTER YOUR STARTING PRICES FROM YOUR SERVICES")
        capacity=input("ENTER YOUR BUSINESS'S CAPACITY")
    p=details()
    print(p)
    
        
    if name=="HOSPITAL":
        doctors=input("ENTER HOW MANY DOCTORS YOUR HOSPITAL HAVE: ")
        rooms=input("ENTER HOW MANY PRIVATE ROOMS ARE AVAILABLE: ")
        room2=input("ENTER HOW MANY SEMI -PRIVATE ROOMS ARE AVAILABLE: ")
        room3=input("ENTER HOW MANY GENERAL ROOMS ARE AVAILABLE: ")
        days=input("ENTER YOUR WORKING DAYS NUMBER: ")
        confirm=input("ENTER 1 IF YOU WANT TO REGISTER AS COMPANY \n 0 IF YOU DO NOT WANT TO REGISTER :")
        if confirm=="1":
            pass
        else:
            quit
    elif role=="RESTAURANT":
        staff=input("ENTER HOW MANY STAFF MEMBERS ARE IN YOUR RESTAURANT:" )
        tables=input("ENTER MAXIMUM TABLES: ")
        days=input("ENTER HOW MANY WORKING DAYS NUMBER: ")
        confirm=input("ENTER 1 IF YOU WANT TO REGISTER AS COMPANY \n 0 IF YOU DO NOT WANT TO REGISTER :")
        if confirm=="1":
            pass
        else:
            quit
    elif role=="COLLEGE":
        faculty=input("ENTER HOW MANY FACULTY YOU HAVE IN YOUR COLLEGE: ")
        seats=input("ENTER HOW MANY SEATS AVAILABLE IN YOUR COLLEGE: ")
        days=input("ENTER HOW MANY WORKING DAYS NUMBER: ")
        confirm=input("ENTER 1 IF YOU WANT TO REGISTER AS COMPANY \n 0 IF YOU DO NOT WANT TO REGISTER :")
        if confirm=="1":
            pass
        else:
            quit
    else:
        vehicle=input("ENTER TYPES OF VEHICLES YOUR COMPANY HAVE: ")
        num=input("ENTER NUMBER OF VERHICLES OF YOUR COMPANY: ")
        days=input("ENTER HOW MANY WORKING DAYS NUMBER: ")
        confirm=input("ENTER 1 IF YOU WANT TO REGISTER AS COMPANY \n 0 IF YOU DO NOT WANT TO REGISTER :")
        if confirm=="1":
            pass
        else:
            quit
elif role=="SUPER ADMIN":
    print("SERVICES PROVIDED BY MY COMPANY \n 1.HOSPITAL,\n 2.COLLEGE, \n 3.RESTAURANT, \n 4.TRANSPORTATION")
    press=input("PRESS 1,2,3 OR 4 TO MAKE CHANGES IN SERVICES")
    
    class n_det:
        
        print("ENTER YOUR NEW DETAILS: ")
        n_description=input("ENTER NEW DESCRIPTION OF YOUR BUSINESS: ")
        n_contact=input("ENTER YOUR NEW CONTACT DETAILS: ")
        n_branches=input("ENTER HOW MANY OUTLETS YOUR HAVE: ")
        n_city=input("ENTER YOUR NEW CITY: ")
        n_area=input("ENTER YOUR AREA (LOCALITY): ")
        n_address=input("ENTER YOUR NEW COMPLETE ADDRESS")
        n_duration=input("ENTER DURATION OF YOUR BUSINESS(TIMINGS): ")
        n_price=input("ENTER YOUR STARTING PRICES FROM YOUR SERVICES")
        n_capacity=input("ENTER YOUR BUSINESS'S CAPACITY")
    s=n_det()
    

    if press =="1":
        print(s)
    elif press=="2":
        print(s)
    elif press=="3":
        print(s)
    elif press=="4":
        print(s)
    else:
        quit

else:
    choice=input("ENTER Q TO EXIT: ")
    Q=quit
        
    
        
       
        


    


    
        








            

    
        


    
        
                    



