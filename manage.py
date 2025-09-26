from customer import Customer
from atmmoney import ATM
class Manage:
    def __init__(self):
        self.atm=ATM()
        self.customer=[Customer(101,"suresh",2343,25434),
                       Customer(102,"ganesh",5432,34123),
                       Customer(103,"magesh",7854,26100),
                       Customer(104,"naresh",2345,80000),
                       Customer(105,"harish",1907,103400),]
    def loadcashatm(self):
        while True:
            print(f"1.add money")
            print(f"2:exit")
            user_ch=int(input("select the option: "))
            if user_ch==1:
                currency=int(input("give denomination: "))
                noofnotes=int(input("no of notes: "))
                self.atm.loadcash(currency,noofnotes)
                self.atm.printtable()
            elif user_ch==2:
                return
    def showcustomer(self):
        print(f"{"C_id":<5} {"C_name":<15} {"C_pin":<8} {"C_accBalance":<15}")
        print("-"*45)
        for i in self.customer:
            print(f"{i.accno:<5} {i.name:<15} {i.pin:<8} {i.accbalance:<10}")
        return
    def validuser(self,accno,accpin):
        for i in self.customer:
            if i.accno==accno and i.pin==accpin:
                return i
    def checkbalance(self,cus):
        print(f"{cus.name} {cus.accbalance}")
    
    def checkaccbalance(self,amt,user):
        if amt<=user.accbalance:
            return True
        else:
            return False

    def checkatmbalance(self,amt):
        balance=0
        for i in self.atm.d.values():
            balance+=i[1]
        if amt<=balance:
            return True
        else:
            return False
        
    def checkdenomination(self,amt):
        d_amount={2000:0,500:0,100:0}
        d_amt=amt
        if amt<=5000:
            if d_amt>3000:
                d_amount[2000]=1
                d_amt-=2000
            if d_amt>1000:
                d_amount[500]=1
                d_amt-=500
            if d_amt>1500:
                d_amount[100]=10
                d_amt-=10*100
            else:
                n=min(d_amt//100,15)
                d_amount[100]+=n
                d_amt-=n*100
            while d_amt>=2000:
                d_amount[2000]+=1
                d_amt-=2000
            while d_amt>=500:
                d_amount[500]+=1
                d_amt-=500
            while d_amt>=100 and d_amount[100]<=15:
                d_amount[100]+=1
                d_amt-=100
        else:
            d_amount[2000]+=2
            d_amt-=2*2000
            d_amount[500]+=2
            d_amt-=2*500
            d_amount[100]+=10
            d_amt-=10*100
            while d_amt>=2000:
                d_amount[2000]+=1
                d_amt-=2000
            while d_amt>=500:
                d_amount[500]+=1
                d_amt-=500
        return d_amount,d_amt
    
    def stoptransaction(self):
        print("We don't have correct denomination")

    def reduceaccbalance(self,denomination,user):
        for i in self.customer:
            if i.accno ==user.accno:
                for k,j in denomination.items():
                    i.accbalance-=k*j
    def reduceatmbalance(self,denomination):
        for i,j in self.atm.d.items():
            for x,y in denomination.items():
                if i==x:
                    self.atm.d[i][1]-=y*x
                    self.atm.d[i][0]-=y

    def withdrawprocess(self,user):
        while True:
            print("withdraw amount should be more than 100 and less than 10000")
            user_ch=int(input("enter the pin: "))
            if user_ch==user.pin:
                amt=int(input("enter the amount to withdraw: "))
                v=self.checkatmbalance(amt)
                if v:
                    accbalance=self.checkaccbalance(amt,user)
                    if accbalance:
                        denomination,remining_money=self.checkdenomination(amt)
                        if remining_money!=0:
                            self.stoptransaction()
                            return
                        else:
                            self.reduceaccbalance(denomination,user)
                            self.reduceatmbalance(denomination)
                            print("Money is successfully withdraw")
                            return

                    else:
                        print("you don't have enough balance in account")
                        return
                else:
                    print("ATM don't have enough money")
                    return
    def transferprocess(self,user):
        print("Transfer amount between 1000 to 10000 only")
        receiver=int(input("enter the account number of receievr: "))
        exist=False
        for i in self.customer:
            if i.accno==receiver:
                exist=True
                amt=int(input("enter the amount to send"))
                if self.checkaccbalance(amt,user):
                    user.accbalance-=amt
                    i.accbalance+=amt
                    print("monry Transfered successfully")
                    return
                else:
                    print("you don't have enough money to send")
        if not exist:
            print("customer doesn't exists")
            return
        
    def checkatm(self):
        print("Total Balance in ATM:",end=" ")
        total=0
        for i,j in self.atm.d.items():
            total+=self.atm.d[i][1]
        print(total)
        return

    def atmoperation(self):
        accno=int(input("enter the accno: "))
        accpin=int(input("enter the accpin: "))
        validateuser=self.validuser(accno,accpin)
        if validateuser:
            opt={1:"Check balance",2:"Withdraw money",3:"Transfer money",4:"Check ATM balance",5:"Exit"}
            while True:
                for i,j in opt.items():
                    print(f"{i}: {j}")
                ch=int(input("select the operation: "))
                if ch==1:
                    self.checkbalance(validateuser)
                elif ch==2:
                    self.withdrawprocess(validateuser)
                elif ch==3:
                    self.transferprocess(validateuser)
                elif ch==4:
                    self.checkatm()
                elif ch==5:
                    print("exiting from ATM")
                    exit()
                else:
                    print("select valid option")

        else:
            print("your are not the user")
            return