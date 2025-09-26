class ATM:
    def __init__(self):
        self.d={}
    def loadcash(self,currency,noofnotes):
        if currency in self.d:
                self.d[currency][0]+=noofnotes
                self.d[currency][1]+=noofnotes*currency
        else:
            self.d[currency]=[noofnotes,noofnotes*currency]
    def printtable(self):
        print(f"{"Denomination":<13} {"No of Notes":<12} {"value":<10}")
        for i,j in self.d.items():
            print(f"{i:<13} {j[0]:<12} {j[1]:<10}")
            
              
