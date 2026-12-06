from datetime import datetime,timedelta 
import requests
def get_user_date():
	formats = ["%d-%m-%Y","%d/%m/%Y","%Y-%m-%d","%Y/%m/%d"]
	while True:
		user_input=input("Enter the date (YYYY-MM-DD) or (DD-MM-YYYY) ")
		for fmt in formats:
			try:
				parsed_date=datetime.strptime(user_input,fmt).date()
				
			except ValueError:
				continue
			if parsed_date > datetime.now().date():
					print("Future dates aren't supported. Even our greatest economist can't predict the exact future !")
					break

			return parsed_date
		else:
			print("Invalid date format. Please use YYYY-MM-DD or DD-MM-YYYY.")		
def get_exchange_rate(date):
	url="https://api.frankfurter.dev/v2/rates"
	start_date=date - timedelta(days=14)
	params={
		"from":start_date.isoformat(),
		"to":date.isoformat(),
		"base":"USD",
		"quotes":"INR"
	}
	response=requests.get(url,params=params,timeout=10)
	response.raise_for_status()
	data=response.json()
	if not data:
		raise ValueError("No exchange rate available")
	latest=max(data,key=lambda item:item["date"])
	return latest["date"],latest["rate"]

def calculate_cost(invoice,rate):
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
		

if __name__=="__main__":
	invoice=float_positive_input("Enter your invoice amount in $")
	print("Enter the first date")
	first_date=get_user_date()
	effective_date1,exchange_rate1=get_exchange_rate(first_date)

	while True:
		print("Enter the second date")
		second_date=get_user_date()
		if second_date != first_date:
			break
		else:
			print("Both Dates are same. Meaningless quering")

	effective_date2,exchange_rate2=get_exchange_rate(second_date)

	budget=float_positive_input("Enter your budget")

	#Calculation
	first_date_price=calculate_cost(invoice,exchange_rate1)
	second_date_price=calculate_cost(invoice,exchange_rate2)
	diff=abs(first_date_price - second_date_price)
	surplus1=budget-first_date_price
	surplus2=budget-second_date_price
	if(first_date_price>second_date_price):
		best_date=second_date
	elif(first_date_price<second_date_price):
		best_date=first_date
	else:
		best_date="Both date have same cost"

	if(surplus1<0):
		spend1="Out of your Budget"
	elif(surplus1>0):
		spend1="Stays with you"
	else:
		spend1="is the Difference between invoice and your budget\nThat means Invoice is exactly equals our budget"

	if(surplus2<0):
		spend2="Out of your Budget"
	elif(surplus2>0):
		spend2="Stays with you"
	else:
		spend2="is the Difference between invoice and your budget\nThat means Invoice is exactly equals our budget"

	#printing time

	if first_date.isoformat()==effective_date1:
		print(f"Price to be paid on {first_date} with an exchange rate of {exchange_rate1} is {first_date_price:.2f} INR")
	else:
		print(f"no exchange rate record on {first_date} , but on {effective_date1} , rate was {exchange_rate1}\n Hence price on basis of last record is:{first_date_price:.2f}")
	
	if second_date.isoformat()==effective_date2:
		print(f"Price to be paid on {second_date} with an exchange rate of {exchange_rate2} is {second_date_price:.2f} INR")
	else:
		print(f"no exchange rate record on {second_date} , but on {effective_date2} , rate was {exchange_rate2}\n Hence price on basis of last record is:{second_date_price:.2f}")
	
	print(f"Difference between invoices to be paid between 2 dates:\t{diff:.2f}INR")
	print(f"On requested payment date {first_date}: {abs(surplus1):.2f} INR {spend1}")
	print(f"On requested payment date {second_date}: {abs(surplus2):.2f} INR {spend2}")
	
	if first_date_price!=second_date_price:
		print(f"Best date to pay :{best_date} , with a saving of{diff} INR")
	else:
		print("There is no financial advantage between these dates")

