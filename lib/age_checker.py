from datetime import date, datetime
from dateutil.relativedelta import relativedelta

def check_age(date_of_birth):

    min_age = 16

    if not isinstance(date_of_birth, str):
        raise Exception("Wrong format!")
    try:
        dob = datetime.strptime(date_of_birth, "%Y-%m-%d").date()
    except ValueError:
        raise Exception("Wrong format!")
    today = date.today()
    age = relativedelta(today, dob).years

    if age < min_age:
        return f"Access is denied: you are {age} years old, the required age is {min_age}!"
    return "Access has been granted!"