##################### Extra Hard Starting Project ######################

# 1. Update the birthdays.csv

# 2. Check if today matches a birthday in the birthdays.csv

# 3. If step 2 is true, pick a random letter from letter templates and replace the [NAME] with the person's actual name from birthdays.csv

# 4. Send the letter generated in step 3 to that person's email address.
import pandas
import smtplib
import random
birth_dates = pandas.read_csv("birthdays.csv")
print(birth_dates)
lst_names = [name for name in birth_dates["name"]]
print(lst_names)
lst_email = [email for email in birth_dates["email"]]
print(lst_email)
lst_birthyear = [age for age in birth_dates["year"]]
print(lst_birthyear)
lst_birthmonth = [month for month in birth_dates["month"]]
print(lst_birthmonth)
lst_birthday = [day for day in birth_dates["day"]]
print(lst_birthday)
from datetime import datetime
now = datetime.now()
present_month = now.month
present_day = now.day
lst_date_time = []
mail = "gav697495@gmail.com"
password = "wnub qzay psbm vmwt"
for i in range(0,len(lst_names)):
    birth = datetime(lst_birthyear[i], lst_birthmonth[i], lst_birthday[i])
    lst_date_time.append(birth)
print(lst_date_time)
with open("./letter_templates/letter_1.txt") as wish1:
    wishes = wish1.read()
with open("./letter_templates/letter_2.txt") as wish2:
    wishes2 = wish2.read()
lst_wishes = [wishes, wishes2]
for birth_dates in lst_date_time:

    if birth_dates.month == present_month and birth_dates.day == present_day:
        index = lst_date_time.index(birth_dates)
        birthday_wish = random.choice(lst_wishes).replace( "[NAME]",lst_names[index] )
        with smtplib.SMTP("smtp.gmail.com",587) as server:
            server.starttls()
            server.login(user =mail, password =password )
            server.sendmail(from_addr=mail,to_addrs=lst_email[index],msg = birthday_wish)

