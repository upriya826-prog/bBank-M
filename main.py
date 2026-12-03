import json,string,random

class Bank: 
    
    database= "data.json"
    data =[]
    with open ("data.json","r") as fs:
        data = json.loads(fs.read())
        



    @classmethod 
    def __update(cls):
      with open(cls.database, "w") as fs:
        fs.write(json.dumps(cls.data))
        
    

    @classmethod
    def __generate_accountNo(cls):
        digit = random.choices(string.digits ,k=3)
        alpha = random.choices(string.ascii_letters ,k=2)
        special = random.choices("!@#$%^&*()-+" ,k=1)
        all = digit + alpha + special

        random.shuffle(all)
        return "".join(all)



    def createAccount(self):
        info={
            "name" :input("enter your name:"),
            "age" :int(input("enter your age:")),
            "phone" :int(input("enter your contact number:")),
            "email" : input("enter your email id:"),
            "pin"   :int(input("enter your pin:")),
            "accountNo." : Bank.__generate_accountNo(),
            "balance" : 0
        }

        if info ["age"] < 18 or len (str(info["pin"])) != 4:
            print("bank account cannot be created......")

        else:
            print("bank account has been created successfully.....")
            for key , value in info.items():
                print(f"{key}:{value}")
            Bank.data.append(info)
            Bank.__update()
            
    def DepositeMoney (self):
        accountno = input("enter your accountno :")
        pin = int(input("enter your pin :"))

        user = [i for i in Bank.data if i ["accountno."]== accountno and i ["pin"] == pin]

        if user==[]:
            print(" no such user not exists  .....")

        else:
            amount= int(input("enter amount to deposite :"))
            if amount >10000 or amount <0:
                print("sorry the amount is too much to deposite .....")

            else:
                user[0]["balance"] += amount
                Bank.__update() 
                print("amount deposited successfully.......")

    def WithdrawMoney (self):
    
            
              accountno = input("enter your accountno :")
              pin = int(input("enter your pin :"))
    
              user = [i for i in Bank.data if i ["accountno."]== accountno and i ["pin"] == pin]
    
              if user==[]:
                print(" no such user not exists  .....")

              else:
                amount= int(input("enter amount to withdraw :"))
                if user[0] ["balance"]<amount:
                    print("insufficient balance")

                else:
                    user[0]["balance"] -= amount
                    Bank.__update()
                    print("amount withdraw successfully.......")


    def ShowDetails(self):
        accountno = input("enter your accountno :")
        pin = int(input("enter your pin :"))

        user = [i for i in Bank.data if i ["accountno."]== accountno and i ["pin"] == pin]

        if user==False:
            print("user not exists  .....")

        else:
            for key , value in user[0].items():
                print(f"{key}:{value}")





    def UpdateDetails(self):
            accountno = input("enter your accountno : ...")
            pin = int(input("enter your pin :..."))
            user=[]
    
            for i in Bank.data:
                if i ["accountno."]==accountno and i ["pin"]==pin:
                    user.append (i)
    
            if user == False:
                print("no such user exist...")
    
            else:
                print("you cannot change your account number and balance")
    
                print("fill the details for change or leave it empty if no change")
    
                new_info ={
                    "name" : input ("enter your new name :"),
                    "age " : input ("enter your age :"),
                    "email" :input("enter your update email :"),
                    "pin " : input("enter your new pin :"),
                    "contact" : input("enter your new contact :") 

                }

                    

                if new_info["name"] == "":
                    new_info["name"] = user[0]["name"]

                if new_info["age"] == "":
                    new_info["age"] = user[0]["age"]

                if new_info["email"] == "":
                    new_info["email"] = user[0]["email"]

                if new_info["pin"] == "":
                    new_info["pin"] = user[0]["pin"]

                if new_info["contact"] == "":
                    new_info["contact"] = user[0]["contact"]

                    new_info ["accountno."] = user[0]["accountno."]
                    new_info ["balance"] = user[0]["balance"]




                if type (new_info["age"]) ==str:
                    new_info["age"] = int(new_info["age"])

                if type (new_info["pin"]) ==str:
                    new_info["pin"] = int(new_info["pin"])

                if type (new_info["contact"]) ==str:
                    new_info["contact"] = int(new_info["contact"])


                 
                for i in new_info:
                    if new_info[i] != user[0][i]:
                        continue
                    else:
                        user[0][i] = new_info[i]

                Bank.__update()
                print("your details has been updated successfully....")





    def DeleteDetails(self):
        accountno = input("enter your accountno : ...")
        pin = int(input("enter your pin :..."))
        user=[]

        for i in Bank.data:
            if i ["accountno."]==accountno and i ["pin"]==pin:
                user.append (i)

        if user == False:
            print("no such user exist...")

        else:
            Bank.data.remove(user[0])
            Bank.__update()
            print("your account has been deleted successfully....")



user = Bank()
print("press 1 for creating new bank account")
print("press 2 for depositing money in your account")
print("press 3 for withdrawing money from your account")
print("press 4 for show details ")
print("press 5 for updating details ")
print("press 6 for deleting details ")




choice=int(input("enter your choice z : "))
if choice ==1:
    user.createAccount()
if choice ==2:
    user.DepositeMoney()
if choice ==3:
    user.WithdrawMoney()
if choice ==4:
    user.ShowDetails()
if choice ==5:
    user.UpdateDetails()
if choice ==6:
    user.DeleteDetails()





     



    























     




















