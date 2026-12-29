'''Write a program that uses datetime module within a class. 
Enter manufacturing date and expiry date of the product. 
The program must display the years, months and days that are left for expiry.
'''


from datetime import date 
from dateutil.relativedelta import relativedelta

class Product :
    
    def get_date(self):
        print("Enetr Manufacturing Date")
        d1,m1,y1 = map(int,input(" DD MM YYYY : ").split())
        
        print("Enter Expiry Date")
        d2,m2,y2 = map(int,input("DD MM YYYY :").split())
        
        self.mfg_date = date(y1,m1,d1)
        self.exp_date = date(y2,m2,d2)
        
    def calculate_expiry(self):
        today = date.today()
        
        if self.exp_date < today :
             print(" product is already expiry")
             
        else :
            
            differance = relativedelta(self.exp_date - today)
            
            print("\n time left for ")
            print("Years :",differance.year)
            print("Month :",differance.month)
            print("Days :",differance.day)
            
            
    def display(self):
        print("\nManufacturing Date:", self.mfg_date)
        print("Expiry Date:", self.exp_date)
            
obj = Product()
obj.get_date()
obj.display()
obj.calculate_expiry()