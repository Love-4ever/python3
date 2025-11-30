# Taking Total amount as input from user
Amount = int(input("Please Enter Amount for Withdraw"))

# Calculating the number of notes in different denominationss
note1 = Amount//100
note2 = (Amount%100)//50
note3 = ((Amount%100)%50)//10

print("$100 note", note1)
print("$50 note", note2)
print("$10 note", note3)

