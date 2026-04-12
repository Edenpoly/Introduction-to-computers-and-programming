"""Template for the main Python module to be implemented in the Week 8 lab
and as homework. Copy or rename this file to 'lab7.py', i.e., drop the suffix
'_template' and add your team's information as string variables below.

This week's task contain implementation tasks as well computational complexity
analysis (in Task 1) and describing a recurrence relation (in Task 2). It is
strongly recommended that you solve the Tutorial 7 activities before starting
with the lab.
"""

student_id1 = '325755213'
student_id2 = '213030885'
student_id3 = '345880843'

# Task 1

def num_decimal_digits(n):
    """Counts the number of decimal digit (ndd) of 
    a positive integer.

    Params: n, non-negative integer n
    Output: number of digits in decimal representation of n

    For example:
    >>> num_decimal_digits(5)
    1
    >>> num_decimal_digits(0)
    1
    >>> num_decimal_digits(10)
    2
    >>> num_decimal_digits(87)
    2
    >>> num_decimal_digits(100)
    3

    Algorithm based on recurrence relation:
    ndd(n) = 1              for n<10
    ndd(n) = 1 + ndd(n//10) for n>=10

    The computational complexity is ...
    """
    
    


def power_basic(x, n):
    """Computes an integer power of a number.

    Params : x, number
             n, non-negative int
    Returns: x to the power of n (float)

    For example:
    >>> power_basic(10, 2)
    100.0
    >>> power_basic(2, 5)
    32.0
    >>> power_basic(23, 0)
    1.0
    >>> power_basic(3, 4)
    81.0

    Implementation is based on recurrence relation:
    power(x, 0) = 1.0
    power(x, n) = x*power(x, n-1) for n > 1

    The computational complexity is ...
    """
    pass

def power_advanced(x, n):
    """Also computes an integer power of a number.

    Params : x, number
             n, non-negative int
    Returns: x to the power of n (float)

    For example:
    >>> power_advanced(10, 2)
    100.0
    >>> power_advanced(2, 5)
    32.0
    >>> power_advanced(23, 0)
    1.0

    Algorithm is based on recurrence relation

    power(x, 0) = 1.0
    power(x, n) = power(x**2, n//2) for n even
    power(x, n) = x*power(x, n-1) otherwise

    The computational complexity is...
    """
    pass

# Task 2: 
            
def prime_factorisation(n):
    """Computes prime factorisation of a number.

    Params : n, positive integer
    Returns: list containing prime numbers p1, ..., pk
             in non-descending order such that
             p1*p2*...*pk == n

    Note that the product of an empty list of numbers
    is defined to be 1.

    For example:
    >>> prime_factorisation(1)
    []
    >>> prime_factorisation(9)
    [3, 3]
    >>> prime_factorisation(10)
    [2, 5]
    >>> prime_factorisation(42)
    [2, 3, 7]
    >>> prime_factorisation(100)
    [2, 2, 5, 5]

    Algorithm is based on recucrrence relation:
    ...
    """
    pass

# Task 3: Root finding

from sys import float_info

def root(f, a, b, eps=0.000000001):
    """Approximates root of a continuous function.

    Params : f, function that implements some continuous mathematical function
                in one variable
             a, float such that f(a) < 0
             b, float such that a < b and f(b) > 0
             eps, optional upper bound to approximation accuracy

    Returns: float x such that
             - a < x < b
             - f(x) == 0 or |x - r| < eps for some r with f(r) == 0
    
    For example:
    >>> from math import log, isclose
    >>> isclose(root(log, 0.1, 2), 1.0)
    True
    >>> def l(x): return 4*x - 10
    >>> isclose(root(l, 0, 10), 2.5)
    True
    >>> def p(x): return 1 - x**2
    >>> isclose(root(p, -2, 0), -1.0)
    True
    """
    pass


# Task 4: Two Sum

def two_sum_unsorted(seq, x):
    """Identifies two elements in a sequence that add up to a specific sum.
    
    Params : seq, sequence of floats
             x, float
    Returns: two indices i and j such that i < j and seq[i]+seq[j] == x
             or None if no such pair indices exists
             (in case of multiple possible solutions, the function
             returns lexicographically smallest one)

    For example
    >>> two_sum_unsorted([7, 1, 12, 9, 3], 15)
    (2, 4)
    >>> two_sum_unsorted([7, 1, 12, 9, 3], 20) is None
    True
    >>> two_sum_unsorted([7, 1, 12, 9, 3], 10)
    (0, 4)

    The time complexity of the function is ?
    """
    pass

def binary_search(x, seq, a=0, b=None):
    pass

def two_sum_sorted(seq, x):
    """Identifies two elements in a sorted sequence that add up to a specific sum.
    
    Params : seq, sorted sequence of floats
             x, float
    Returns: two indices i and j such that i < j and seq[i]+seq[j] == x
             or None if no such pair indices exists
             (in case of multiple possible solutions, the function
             returns the one with the smallest i value)

    For example
    >>> two_sum_sorted([1, 3, 7, 9, 12], 15)
    (1, 4)
    >>> two_sum_sorted([1, 3, 7, 9, 12], 20) is None
    True
    >>> two_sum_sorted([1, 3, 7, 9, 12], 10)
    (0, 3)

    The time complexity of the function is O(n log n) by
    using binary_search to efficiently try to find the index
    of ...
    """
    pass


if __name__=='__main__':
    import doctest
    doctest.testmod(verbose=True)