field1 = 67
field2 = 45
field3 = 34
field4 = 25
field5 = 99

total = field1 + field2 + field3 + field4 + field5 
average = total / 5 

print("print total",total )
print("print average",average)

# Price per  kg is 15 ruppes - calulate total earnings 
price_per_kg = 15
earnings = total * price_per_kg
print("Total earnings     : Rs.", earnings)

#--- Floor Division (//) and Moudulus (%) ---
# Pack  the harvest into bags of 25 kg each
bags      = total // 25
leftover = total % 25

print("Full bags packed       :",bags)
print("Leftover grain      :",leftover,"kg")

#---Comparison Operators (>, <, ==, >=)---
#Compare this year's harvest with last year 
last_year = 500
print("Better than last year?    :",total> last_year)
print("Same as last year?    :",total == last_year)
print("At last as good?      :",total >= last_year)

#---Assignment Operators (+=, -=) ---
# A bonus  field  adds 30kg to the total
total += 30
print("After bonus crop   :", total, "kg")

# Subtract 15kg saved as seeds for next season 
total -= 15
print("After seed reserver   :","kg")

# Final bag count after all adjustments
bags = total // 25
print("Final bags packed   :",bags)