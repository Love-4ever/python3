# Take marks as input from users
print("Enter The Marks Obtained In The Following Subjects")
math = int(input("Mathematics :"))
science = int(input("Science :"))
english = int(input("English :"))
korean = int(input("Korean :"))

# Lets calculate the percentage of marks
sum = math+english+science+korean
print("The sum of the 4 subjects are")

perc = (sum/400)*100


print(perc)