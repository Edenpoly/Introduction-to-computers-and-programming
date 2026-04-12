"""Template for the main Python module to be implemented in the Week 2 lab
and as homework. Copy or rename this file to 'lab2.py', i.e., drop the suffix
'_template' and add your team's information as string variables below.

When running this module as a script, it will run all the provided examples
of function calls in the docstrings as test cases and produce a summary
for how many of those test cases the function implementation behave as
expected. Note that as part of your work on this week's task, you will add
more test cases (and function definitions) to this module.

In many cases, the heads and docstrings of functions are already given but
the body of the function contains only a single 'pass' statement. Replace
this statement with a correct function definition. The statement does
nothing and is only there because function bodies cannot be empty in Python.
Providing the 'pass' statement allows you to already run the file as a
script with only a part of the functions implemented."""

student_id1= "324910660"
student_email1= "dianashutvin@gmail.com"

student_id2 = "325755213"
student_email2 = "eden.polyatsky2@gmail.com"

### Task 1


def is_leap_year(year):
    """ Input : Positive integer, year
        Output: Whether year was a leap year in Gregorian calendar
    
    For example:
    >>> is_leap_year(1)
    False
    >>> is_leap_year(100)
    False
    >>> is_leap_year(2000)
    True
    >>> is_leap_year(2019)
    False
    >>> is_leap_year(2040)
    True
    >>> is_leap_year(2100)
    False
    """
    if (year%4==0 and year%100 != 0) or year%400==0:
        return True
    else:
        return False

# Write here your function leap_year_user_message
# Do not forget to add a a docstring with 
# short general description, input/output description
# and input/output examples

from datetime import date 

def leap_year_user_message(year):
    """ Input: Positive integer, year
        Output: string 'Year [YEAR] [was|was not|is|is not|will be|will not be] a leap year'

        For example:
        >>> leap_year_user_message(1000)
        'Year 1000 was not a leap year'
        >>> leap_year_user_message(2000)
        'Year 2000 was a leap year'
        >>> leap_year_user_message(2024)
        'Year 2024 was a leap year'
        >>> leap_year_user_message(2025)
        'Year 2025 is not a leap year'
        >>> leap_year_user_message(2030)
        'Year 2030 will not be a leap year'
    """
    current_year=date.today().year
    leap=is_leap_year(year)

    if year < current_year:
        verb = 'was'
        neg_verb = 'was not'
    elif year == current_year:
        verb = 'is'
        neg_verb = 'is not'
    else:
        verb = 'will be'
        neg_verb = 'will not be'

    if leap:
        return 'Year '+str(year)+' '+verb+' a leap year'
    else:
        return 'Year '+str(year)+' '+neg_verb+' a leap year'
 

### Task 2
# Write here your function next_triangular number.
# Do not forget to add a docstring with at least
# three useful input/output examples

def next_triangular_number(num):
    """Return the smallest triangular number greater than or  equal to the input
        
        Input: positive integer number
        Output: Return number wich is the smallest triangular number greater or equal to num

        For example:
        >>> next_triangular_number(2)
        3
        >>> next_triangular_number(8)
        10
        >>> next_triangular_number(30)
        36
        """  
    n = 1 
    tri_num = 1
    while tri_num < num:
        n = n+1
        tri_num=(n*(n+1))//2
    return tri_num           

### Task 3
def n_even_fibonacci(n):
    """Computes an initial set of the even Fibonacci numbers.

    Input : Number n of even Fibonacci numbers to compute
    Output: List of the first n even Fibonacci numbers
            in ascending order.

    For example:
    >>> n_even_fibonacci(0)
    []
    >>> n_even_fibonacci(5)
    [0, 2, 8, 34, 144]
    >>> n_even_fibonacci(10)
    [0, 2, 8, 34, 144, 610, 2584, 10946, 46368, 196418]
    >>> n_even_fibonacci(12)
    [0, 2, 8, 34, 144, 610, 2584, 10946, 46368, 196418, 832040, 3524578]
    """
    if n==0:
        return []

    F1=0 
    F2=1
    even_list_fib= [0]
    while len(even_list_fib)<n:
        Fn=F1+F2
        F1=F2
        F2=Fn
        if Fn%2 == 0:
            even_list_fib=even_list_fib + [Fn]
    return even_list_fib        




### Task 4
# Write here your function e_approximation.
# Do not forget to add a a docstring with
# short general description, input/output description
# and the input/output examples given on the lab sheet.

def e_approximation(precision):
    """Approximates the constant e by summing terms of its series until reaching the desired precision

    Input: A float number that determines how accurate the approximation should be.
    Output: A float number that shows the approximation of e, rounded to 6 decimal places.

    For example:
    >>> round(e_approximation(0.1), 6)
    2.666667
    >>> round(e_approximation(0.01), 6)
    2.716667
    >>> round(e_approximation(0.001), 6)
    2.718056
    >>> round(e_approximation(0.0001), 6)
    2.718254
    """
    n=0
    total=0.0
    first_num=1.0
    next_num=1/(n+1)
    if precision <= 0:
        raise ValueError("precision must be positive")
    while next_num > precision / 2:
        total= total+first_num
        n=n+1
        next_num=first_num/n
        first_num=next_num    
    return round(total,6)


    
  
### Task 5
margin = 0.1
vat_rate = 0.17


# Modify the end_price function below such that all test
# cases work. Also update the docstring to reflect the extended
# input possibilities
def end_price(purchase_price, category='other', best_before_days=None):
    """Computes customer price for product.

    Input : purchase price of product,
            product category,
            number of days before 'best-before-date' or None
    Output: customer price including profit margin,
            potential discount, and VAT, rounded to 2 decimals

    For example:
    >>> end_price(10)
    12.87
    >>> end_price(10, 'fruit', 3)
    7.7
    >>> end_price(10, 'fruit')
    11.0
    >>> end_price(10, 'fruit', 1)
    4.4
    >>> end_price(10, 'bread', 10)
    12.87
    >>> end_price(10, 'fruit', 10)
    11.0
    >>> end_price(10, 'bread', 1)
    5.15
    """
    profit = purchase_price * margin
    price_with_profit = purchase_price + profit
    if best_before_days ==None:
        discount = 0
    elif best_before_days <= 1:
        discount = price_with_profit * 0.6
    elif best_before_days <= 3:
        discount = price_with_profit * 0.3
    else:
        discount = 0

    gross_price = price_with_profit - discount
    if category == "fruit" or category == "vegetable":
        vat = 0
    else:
        vat = gross_price * vat_rate
    return round(gross_price + vat, 2)


###
# The below code allows you to run this file as a script.
# When doing so it will check wether all contained function
# indeed behave as they are described in the input/ouput
# examples given in their docstring.
if __name__ == "__main__":
    import doctest

    doctest.testmod(verbose=True)
