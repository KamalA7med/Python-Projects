class MyMath:
    def Sum(self,x,y):
            return x+y
    def Subtract(self,x,y):
          return x-y
    def Divison(self,x,y):
          return x/y
    def Multiplication(self,x,y):
          return x*y
    def Power(self,num,power):
          return num**power
    def moduls(self,num,numw2):
          return num%numw2
    def squareroot(self,num):
          for i in range(0,(num//2)+1):
                if i*i==num:
                      return i
          return -1 