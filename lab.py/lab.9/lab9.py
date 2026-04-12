
"""Template for the main Python module to be implemented in the Week 9 lab
and as homework. Copy or rename this file to 'lab9.py', i.e., drop the suffix
'_template' and add your team's information as string variables below.

In this week's tasks you are required for the most part to rewrite and analyse
functions that are already given. Specifically, in Task 1 you are supposed
to expose bugs in the given functions. For that:

1. Note that it is the desired outcome of the lab that this file produces
a message about failed tests when run as a script.

2. You should install the MyPy type checker to expose bugs that can be
detected on the type level (those should show in the Problems tab of
vscode). See the instructions under "before class" on the lab sheet.
"""

student_id1 = "325755213"
student_id2 = "213030885"
student_id3 = "345880843"

from typing import Collection, Sequence

# Task 1: Bug identification and correction
#
# To each of the following functions add one or more test case
# that expose the bugs contained in the version of the function
# with suffix "_buggy". Moreover, where appropriate use type
# annotations to expose bugs that can be seen via static
# type checking.
#
# Afterwards give corrected implementations in the
# version of the function without the suffix "_buggy".
# Do not forget to also add your text cases there to validate
# if the corrected versions correctly solve them.

def max_sum_prefix_buggy(seq):
    """Identifies sequence prefix with maxium sum.
    
    Params : seq, non-empty sequence of numbers
    Returns: non-empty prefix of maximum sum
             (the shortest in case several prefixes have the same sum)

    For example:
    >>> max_sum_prefix_buggy([2, -1, 2, -2])
    [2, -1, 2]
    >>> max_sum_prefix_buggy([2, -3, 10, -2, -1, 2, -3])
    [2, -3, 10]
    >>> max_sum_prefix_buggy([-1, -2, -3])
    [-1]


    Test cases exposing the bug:
    >>> max_sum_prefix_buggy([1, 2])
    [1, 2]
    >>> max_sum_prefix_buggy([1, 2, 3])
    [1, 2, 3]
    >>> max_sum_prefix_buggy([5, -1])
    [5, -1]
    """
    res = seq[:1]                    
    for i in range(2, len(seq)):   # BUG: does not include i == len(seq) (misses full prefix)   
        if sum(res) < sum(seq[:i]):  
            res = seq[:i]            
    return res       

def max_sum_prefix(seq):
    """Identifies sequence prefix with maxium sum.
    
    Params : seq, non-empty sequence of numbers
    Returns: non-empty prefix of maximum sum
             (the shortest in case several prefixes have the same sum)

    For example:
    >>> max_sum_prefix([2, -1, 2, -2])
    [2, -1, 2]
    >>> max_sum_prefix([2, -3, 10, -2, -1, 2, -3])
    [2, -3, 10]
    >>> max_sum_prefix([-1, -2, -3])
    [-1]


    Additional test cases:
    >>> max_sum_prefix([1, 2])
    [1, 2]
    >>> max_sum_prefix([1, 2, 3])
    [1, 2, 3]
    >>> max_sum_prefix([5, -1])
    [5, -1]
    """
    res = seq[:1]
    # check all prefix lengths from 2 up to and including len(seq)
    for i in range(2, len(seq) + 1):
        # use strict inequality to keep the shortest prefix in case of ties
        if sum(res) < sum(seq[:i]):
            res = seq[:i]
    return res               

def binary_search_buggy(x, seq, a=None, b=None):
    """
    >>> binary_search_buggy(2, [1, 2, 3, 4])
    1
    >>> binary_search_buggy(3, [1, 2, 3, 4])
    2
    >>> binary_search_buggy(3, [1, 2, 3, 4, 5])
    2
    """
    a = a or 0
    b = b or len(seq)-1
    if a > b:
        return None
    
    c = (a+b)//2
    if seq[c] == x:
        return c
    
    if seq[c] < x:
        return binary_search_buggy(x, seq, c, b)
    return binary_search_buggy(x, seq, a, c)

def binary_search(x, seq, a=None, b=None):
    """
    >>> binary_search(2, [1, 2, 3, 4])
    1
    >>> binary_search(3, [1, 2, 3, 4])
    2
    >>> binary_search(3, [1, 2, 3, 4, 5])
    2
    """
    pass

def second_largest_buggy(coll):
    """Find the second largest element of a collection.

    Params : coll, collection with at least two distinct values
    Returns: value v in coll such that there is exactly one value
             w > v such that w also in coll
    
    >>> second_largest_buggy([1, 2, 4, 3])
    3
    """
    largest = max(coll[0], coll[1])
    second_largest = min(coll[0], coll[1])
    for i in range(2, len(coll)):
        if coll[i] > largest:
            second_largest = largest
            largest = coll[i]
        elif coll[i] > second_largest:
            second_largest = coll[i]
    return second_largest

def second_largest(coll):
    """Find the second largest element of a collection.

    Params : coll, collection with at least two distinct values
    Returns: value v in coll such that there is exactly one value
             w > v such that w also in coll

    For example:
    >>> second_largest([1, 2, 4, 3])
    3

    The computational complexity of the function is O(n), i.e.,
    it does not sort the input collection.
    """
    pass

# Task 2: Decomposition
#
# Rewrite both functions below by extracting at helper functions and applying
# other simplifications as suitable. Leave the original version of the function
# (with suffix "monolithic" add is) and provide the rewritten function body
# under the function heads without that suffix. 
#
# For the second function, the provided function definition has a slightly
# different "signature" with different parameters than the original function.
# This makes the function more flexible and allows for greater simplification.
#
# Define helper functions with specification and test cases as suitable.

from string import ascii_lowercase, ascii_uppercase, ascii_letters, \
                   digits, punctuation

def consecutive_free_seats_monolithic(seats, group_size):
    """Finds list of available consecutive seats for group.

    Params: seats, list of lists of bools representing where
              each outer list represents rows of seats in cinema (from front to back)
              and each inner list represents seat booking status (1 if booked, 0 if free)

    Returns: a list of ticket strings (e.g. ['2A', '2B']) 
             represensing  consecutive block of group_size seats as far back in
             where rows are 1-based and seats in rows are letters (A, B, C...);
             or None if no free block of sufficient size exists.

    >>> hall = [
    ...     [1, 1, 0, 0, 1],
    ...     [1, 0, 0, 0, 1], 
    ...     [0, 1, 1, 0, 0]
    ... ]
    >>> consecutive_free_seats_monolithic(hall, 2)
    ['3D', '3E']
    >>> consecutive_free_seats_monolithic(hall, 3)
    ['2B', '2C', '2D']
    >>> print(consecutive_free_seats_monolithic(hall, 4))
    None
    """
    letters = ascii_uppercase # 'ABC...'
    
    for row_idx in range(len(seats)-1, -1, -1):
        row = seats[row_idx]
            
        for seat_idx in range(len(row) - group_size + 1):
            is_blocked = False
            for k in range(group_size):
                if row[seat_idx + k] == 1:
                    is_blocked = True
                    break
            
            if not is_blocked:
                # convert found seats to ticket strings
                tickets = []
                for k in range(group_size):
                    # Convert row index to string (1-based)
                    row_str = str(row_idx + 1)
                    # Convert seat index to letter
                    seat_letter = letters[seat_idx + k]
                    tickets.append(row_str + seat_letter)
                return tickets
                
    return None

def _find_free_block_start(row, group_size):
    """Find the first (leftmost) start index of a consecutive free block.

    Params: row, list of seat statuses (1 booked, 0 free)
            group_size, positive int
    Returns: the smallest index i such that row[i:i+group_size] are all 0,
             or None if no such block exists.

    >>> _find_free_block_start([1, 1, 0, 0, 1], 2)
    2
    >>> _find_free_block_start([1, 0, 0, 0, 1], 3)
    1
    >>> print(_find_free_block_start([0, 1, 0], 2))
    None
    """

    if group_size <= 0 or group_size > len(row):
        return None

    for seat_idx in range(len(row) - group_size + 1):
        blocked = False
        for k in range(group_size):
            if row[seat_idx + k] == 1:
                blocked = True
                break
        if not blocked:
            return seat_idx

    return None

    
def _block_to_tickets(row_idx, seat_idx, group_size, letters=ascii_uppercase):
    """Convert a found block location into ticket strings.

    Params: row_idx, 0-based row index
            seat_idx, 0-based seat index (start of the block)
            group_size, positive int
            letters, string of seat letters (default A, B, C, ...)
    Returns: list of ticket strings like ['2B', '2C', ...]

    >>> _block_to_tickets(2, 3, 2)
    ['3D', '3E']
    >>> _block_to_tickets(1, 1, 3)
    ['2B', '2C', '2D']
    """
    row_str = str(row_idx + 1)  # rows are 1-based in the output
    tickets = []
    for k in range(group_size):
        tickets.append(row_str + letters[seat_idx + k])
    return tickets



def consecutive_free_seats(seats, group_size):
    """Finds list of available consecutive seats for group.

    Params: seats, list of lists of bools representing where
              each outer list represents rows of seats in cinema (from front to back)
              and each inner list represents seat booking status (1 if booked, 0 if free)

    Returns: a list of ticket strings (e.g. ['2A', '2B']) 
             represensing  consecutive block of group_size seats as far back in
             where rows are 1-based and seats in rows are letters (A, B, C...);
             or None if no free block of sufficient size exists.

    >>> hall = [
    ...     [1, 1, 0, 0, 1],
    ...     [1, 0, 0, 0, 1], 
    ...     [0, 1, 1, 0, 0]
    ... ]
    >>> consecutive_free_seats(hall, 2)
    ['3D', '3E']
    >>> consecutive_free_seats(hall, 3)
    ['2B', '2C', '2D']
    >>> print(consecutive_free_seats(hall, 4))
    None
    """

    letters = ascii_uppercase

    for row_idx in range(len(seats) - 1, -1, -1):
        row = seats[row_idx]
        start = _find_free_block_start(row, group_size)
        if start is not None:
            return _block_to_tickets(row_idx, start, group_size, letters)

    return None


def is_strong_password_monolithic(password:str, min_chars=8, needs_upper=True, 
                       needs_lower=True, needs_digit=True, 
                       needs_special=True):
    """Determines whether candidate password satisfies set of criteria.
    
    Params: password, string representing the candidate password
            min_chars, positive int, minimum number of required characters (default 8)
            needs_upper, bool, whether password needs an upper case letter (default True)
            needs_lower, bool, whether password needs a lower case letter (default True)
            needs_digit, bool, whether password needs a digit (default True)
            needs_special, bool whether password needs to contain a special character (default True)

    Returns: True if password satisfies all required criteria, False otherwise.

    For example:
    >>> is_strong_password_monolithic('password')
    False
    >>> is_strong_password_monolithic('PASSWORD123!')
    False
    >>> is_strong_password_monolithic('PASSWORD123!', needs_lower=False)
    True
    >>> is_strong_password_monolithic('Password123!')
    True
    >>> is_strong_password_monolithic('my2ndPasswordIsStrong', 12)
    False
    >>> is_strong_password_monolithic('my_2nd_password_is_STRONG', 12)
    True
    >>> is_strong_password_monolithic('my2ndPasswordIsStrong', 12, needs_special=False)
    True
    """
    if len(password) < min_chars:
        return False
    
    if needs_digit:
        has_digit = False
        for char in password:
            if char.isdigit():
                has_digit = True
                break
        if not has_digit:
            return False
    
    if needs_upper:
        has_upper = False
        for char in password:
            if char.isupper():
                has_upper = True
        if not has_upper:
            return False
        
    if needs_lower:
        has_lower = False
        for char in password:
            if char.islower():
                has_lower = True
        if not has_lower:
            return False
    
    if needs_special:
        special_chars = punctuation
        has_special = False
        for char in password:
            if char in special_chars:
                has_special = True
                break
                
        return has_special
    
    return True

# Put helper function(s) for is_strong_password here

def _contains_from_charset(password, charset):
    """Checks whether password contains at least one character from charset.

    Params: password, string
            charset, string representing a set of allowed characters
    Returns: True iff there exists a character c in password such that c in charset.

    >>> _contains_from_charset("abc", digits)
    False
    >>> _contains_from_charset("abc2", digits)
    True
    >>> _contains_from_charset("Hello", ascii_uppercase)
    True
    >>> _contains_from_charset("hello", ascii_uppercase)
    False
    >>> _contains_from_charset("wow!", punctuation)
    True
    """
    for ch in password:
        if ch in charset:
            return True
    return False



def is_strong_password(password, min_chars=8, 
                       required_charsets={digits, 
                                          ascii_lowercase, 
                                          ascii_uppercase,
                                          punctuation}):
    """Determines whether candidate password satisfies set of criteria.
    
    Params: password, string representing the candidate password
            required_charsets, set of strings, from each of which the
               string is required to contain at least one character
               (default lower case, uper case, digits, and 
               punctuation character)

    Returns: True if password satisfies all required criteria,
        False otherwise.

    For example:
    >>> is_strong_password('password')
    False
    >>> is_strong_password('PASSWORD123!')
    False
    >>> up_dig_spec = {ascii_uppercase, digits, punctuation}
    >>> is_strong_password('PASSWORD123!', 8, up_dig_spec)
    True
    >>> is_strong_password('Password123!')
    True
    >>> is_strong_password('my2ndPasswordIsStrong', 12)
    False
    >>> is_strong_password('my_2nd_password_is_STRONG', 12)
    True
    >>> up_low_spec = {ascii_uppercase, ascii_lowercase, digits}
    >>> is_strong_password('my2ndPasswordIsStrong', 12, up_low_spec)
    True
    """
    if required_charsets is None:
        required_charsets = {digits, ascii_lowercase, ascii_uppercase, punctuation}

    if len(password) < min_chars:
        return False

    for charset in required_charsets:
        # Invariant: for every charset already checked, password contains
        # at least one character from it.
        if not _contains_from_charset(password, charset):
            return False

    return True



# Task 3: Longest Increasing Subsequence

# define helper function with spec as required
def greater_than(x, lst):
    """Return the list of elements in lst that are strictly greater than x,
    preserving order.

    >>> greater_than(3, [1, 5, 2, 6, 4])
    [5, 6, 4]
    >>> greater_than(10, [1, 2, 3])
    []
    """
    res = []
    for a in lst:
        if a > x:
            res.append(a)
    return res



def longest_increasing_subseq(lst):
    """Finds longest increasing subsequence of list.
    
    Params : lst, list of floats
    Returns: longest list res such that
             - res = [lst[i0], ..., lst[iK-1]]
             - i0 < ... < iK-1
             - lst[i0] < lst[i2] < ... < lst[iK1]
            
    For example:
    >>> longest_increasing_subseq([1, 3, 2])
    [1, 3]
    >>> longest_increasing_subseq([3, 1, 2, 2, 4, 1, 2])
    [1, 2, 4]
    >>> longest_increasing_subseq([1, 4, 8, 2, 5, 7, 3, 6, 9])
    [1, 4, 5, 7, 9]

    Let greater_than(x, lst) be the list of all elements of list lst that are
    greater than x (in the same order as in lst).

    The implementation is based on the self-reduction:

    lis(lst) = lst                     if n <= 1
             = best_wo_first           if len(best_wo_first) > len(best_with_first)
             = best_with_first         otherwise
    
    where best_with_first = [lst[0]] + lis(greater_than(lst[0], lst[1:]))
          best_wo_first = lis(lst[1:])

    The computational complexity is at least O(2^n) in the worst-case
    because even for input lst=[1, ..., n] the number of subcalls is
    2^n.
    """
    if len(lst) <= 1:
        return lst

    best_wo_first = longest_increasing_subseq(lst[1:])
    best_with_first = [lst[0]] + longest_increasing_subseq(greater_than(lst[0], lst[1:]))

    if len(best_wo_first) > len(best_with_first):
        return best_wo_first
    return best_with_first


# Task 4: 

def minsum_start_inefficient(seq, k):
    """Identifies subsequence of presribed length with smallest
    sum.

    Params : seq, sequence of floats (of length n)
             k, subsequence length such that k<=n
    Returns: int i with 0 < i <= n-k such that seq[i:i+k] has
             the smallest sum across all slices of seq of length k

    Has no side effects on lists and in case of ties, returns the 
    smallest index with the described property.

    For example:
    >>> minsum_start_inefficient([50, 100, 10, 50, 200], 2)
    2
    >>> minsum_start_inefficient([0, 1, 0], 2)
    0

    The complexity of the function in n and k is ?,
    which, if we set k=n//2, is ?.
    """
    best_i, best_sum = 0, sum(seq[:k])          # O(k)
    for i in range(len(seq)-k):                 # ?
        sum_from_i = sum(seq[i: i+k])           # ?
        if sum_from_i < best_sum:               # ?
            best_i, best_sum = i, sum_from_i    # ?
    return best_i                               # O(1)


def minsum_start(seq, k):
    """This is an alternative implementation of minsum_start.
    It has the same specification.
    
    For example it also satisfies:
    >>> minsum_start([50, 100, 10, 50, 200], 2)
    2
    >>> minsum_start([0, 1, 0], 2)
    0

    The complexity of the function in n and k is ?,
    which, if we set n=k//2, is ?.

    The correctness of the algorithm can be seen from
    the loop invariant: ?
    """
    best_i = 0                                 # O(1)
    best_sum = sum_from_i = sum(seq[:k])       # O(k)
    for i in range(1, len(seq)-k):             # ?
        sum_from_i += seq[i+k-1]               # ?
        sum_from_i -= seq[i-1]                 # ?
        # INV: sum_from_i ==
        if sum_from_i < best_sum:              # ?
            best_i, best_sum = i, sum_from_i   # ?
    return best_i                              # O(1)


if __name__=='__main__':
    import doctest
    doctest.testmod(verbose=True)
