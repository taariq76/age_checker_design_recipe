## 1. Describe the Problem

As an admin
So that I can determine whether a user is old enough
I want to allow them to enter their date of birth as a string in the format `YYYY-MM-DD`.

As an admin
So that under-age users can be denied entry
I want to send a message to any user under the age of 16 saying their access is denied
And telling them their current age and the required age (16).

As an admin
So that old enough users can be granted access
I want to send a message to any user aged 16 or older to say that access has been granted.


## 2. Design the Function Signature

```python
# Example
def check_age(date_of_birth):
    """Allows user to input their date of birth and check whether they are underage or not

    Parameters:
        date_of_birth: a string in the format 'YYYY-MM-DD' (e.g. '2007-02-26')

    Returns:
        - If the date_of_birth is entered in the wrong type or format, raise an exception
        - If the user is underage it will return access denied, what their current age is and the required age
        - If the user is of age it will return access has been granted

    Side effects:
        stores the date of birth
    """
    pass
```


## 3. Create Examples as Tests

_Make a list of examples of what the function will take and return._

```python
# EXAMPLE

"""
Given the date of birth in the wrong type or format
It raises an exception and returns an error message
"""
age_check("26-02-2007") => ["Wrong format!"]

"""
Given a date of birth lower than 16 years old
It returns access is denied
"""
age_check("2012-05-16") => ["Access is denied: you are 14 years old, the required age is 16!"]

"""
Given a date of birth higher than 16 years old
It returns access has been granted
"""
age_check("2007-02-26") => ["Access has been granted!]

"""
```

## 4. Implement the Behaviour

_After each test you write, follow the test-driving process of red, green, refactor to implement the behaviour._

Here's an example for you to start with:

```python
# EXAMPLE

from lib.extract_uppercase import *

"""
Given a lower and an uppercase word
It returns a list with the uppercase word
"""
def test_extract_uppercase_with_upper_then_lower():
    result = extract_uppercase("hello WORLD")
    assert result == ["WORLD"]
```

Ensure all test function names are unique, otherwise pytest will ignore them!