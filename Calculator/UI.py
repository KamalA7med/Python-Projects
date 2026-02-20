class Calculator_UI:
      def Read_Number(self,message):
            num=int(input(message))
            return num
      def Read_Two_Numbers(self):
            num1=self.Read_Number("Entre The First Number :")
            num2=self.Read_Number("Entre The Second Number:")
            return (num1,num2)
      def Show_Options(self):
            while True:
                  print("Welcom :-)")
                  print("--------------------")
                  print("[1] Add")
                  print("[2] Subtract")
                  print("[3] Multiplication")
                  print("[4] Divion")
                  print("[5] Moduls")
                  print("[6] Power ")
                  print("[7] Square Root ")
                  print("--------------------")
                  option=self.Read_Number("Entre the Oparation Number [1:7]: ")
                  if(option>=1 and option<=7):
                        return option