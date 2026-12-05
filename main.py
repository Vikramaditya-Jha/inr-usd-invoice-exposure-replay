from datetime import datetime 
def get_user_date():
	formats = ["%d-%m-%Y","%d/%m/%Y","%Y-%m-%d","%Y/%m/%d"]
	while True:
		user_input=input("Enter the date (YYYY-MM-DD) or (DD-MM-YYYY) ")
		for fmt in formats:
			try:
				return datetime.strptime(user_input,fmt).date()
			except ValueError:
				continue
		print("Wrong format .Please use date as (YYYY-MM-DD) or (DD-MM-YYYY)")

def calculate_cost(invoice,rate):#just bcz chatGPT askef for it:)
	cost=invoice*rate
	return cost
def float_positive_input(comment):
	while True :
		try:
			user_input=float(input(comment))
			if user_input>0:
				return user_input
			else:
				print("Only positive numbers")
		except ValueError:
			print("Why not try writing numbers only")	
		


#Input functions
invoice=float_positive_input("Enter your invoice amount in $")
print("Enter the first date")
first_date=get_user_date()
exchange_rate1=float_positive_input(f"Enter Exchange Rate on {first_date}")

while True:
	print("Enter the second date")
	second_date=get_user_date()
	if second_date != first_date:
		break
	else:
		print("Both Dates are same. Meaningless quering")

exchange_rate2=float_positive_input(f"Enter Exchange Rate on {second_date}")

budget=float_positive_input("Enter your budget")

#Calculation
first_date_price=calculate_cost(invoice,exchange_rate1)
second_date_price=calculate_cost(invoice,exchange_rate2)
diff=round(abs(first_date_price - second_date_price),2)
surplus1=budget-first_date_price
surplus2=budget-second_date_price
if(first_date_price>second_date_price):
	best_date=second_date
elif(first_date_price<second_date_price):
	best_date=first_date
else:
	best_date="Both date have same cost"



"""I WILL MAKE THE OUTPUT STATEMENTS BETTER"""


if(surplus1<0):
	spend1="Over Budget"
else:
	spend1="Budget Remains"
if(surplus2<0):
	spend2="Over Budget"
else:
	spend2="Budget Remains"
#printing time
print(f"Price to be paid on{first_date}:{first_date_price:.2f}INR")
print(f"Price to be paid on{second_date}:{second_date_price:.2f}INR")
print("Difference between invoices between 2 dates:\n",diff,"INR")
print(f"On {first_date}:{abs(surplus1):.2f} INR {spend1}")
print(f"On {second_date}:{abs(surplus2):.2f} INR {spend2}")
if first_date_price!=second_date_price:
	print(f"Best date to pay :{best_date} , with a saving of{diff}")
else:
	print("There is no financial advantage between these dates")



