# 1. The first thing i did was to import calender
import calendar

# 2. Next, I created input's for the year and month respectively.
year = int(input("Enter Year: "))
month = input("Enter month: ").strip()

# 3. Next, I created a dictinary to hold the names of the month and their respective numbers.
months = {
    "january" : 1, "february" : 2, "march" : 3,
    "april" : 4, "may" : 5, "june" : 6, 
    "july" : 7, "august" : 8, "september" : 9,
    "october" : 10, "november" : 11, "december" : 12
}

# 4. I wrote a code that allows the user to input either the month name or the number and it will still be accepted.
if month.isdigit():
    month_num = int(month)
else:
    month_num = month.get(month.lower())
#5. I wrote a code that prevents users from inputing wrong values and only runs when they input valid inputs.
if month_num >=1 and month_num <=12:
    print(calendar.month(year, month_num))
else:
    print("Invalid month")