amount = int(input("enter the price"))
if(amount>5000):
  discount= amount*(20/100)
  print("20 % discount given")
elif (amount>3000):
  discount=amount*(10/100)
  print("10 % discount given")

else:
  discount= amount*(0/100)
  print("discount not given") 
final_amount= amount-discount
print(final_amount )




          
          
