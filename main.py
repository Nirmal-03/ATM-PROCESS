from manage import Manage
class Main:
    m=Manage()
    opt={1:"Load cash to ATM",2:"show the customer details",3:"show ATM operations"}
    def start(self):
        while True:
            for i,j in self.opt.items():
                print(f"{i}:{j}")
            ch=int(input("select the choice:"))
            if ch==1:
                self.m.loadcashatm()
            elif ch==2:
                self.m.showcustomer()
            elif ch==3:
                self.m.atmoperation()
            else:
                print("exit")
run=Main()
run.start()