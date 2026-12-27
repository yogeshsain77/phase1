total_secounds = int(input("Enter your total secounds : "))
hours = total_secounds // 3600
remaining_secounds = total_secounds % 3600

minuts = remaining_secounds // 60
secounds = remaining_secounds %60
print("Hours : ",hours)
print("Minuts :",minuts)
print("Secounds : ",secounds)