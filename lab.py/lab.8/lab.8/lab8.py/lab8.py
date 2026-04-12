"""Template for the main Python module to be implemented in the Week 9 lab
and as homework. Copy or rename this file to 'lab8.py', i.e., drop the suffix
'_template' and add your team's information as string variables below.

This week's task contain implementation tasks as well computational complexity
analysis and completitons of recurrence relations.
"""

student_id1 = '325755213'
student_id2 = '213030885'
student_id3 = '345880843'

# Task 1: Recursive Functions
#
# Implement each of the following functions recursively without
# using any loop or built-in function (except len).

def gcd(a, b):
    """Finds the greatest common divisor between two numbers.

    Params : a, integer
             b, integer 
             such that not a==b==0
    Returns: maximal integer x such that a%x==0 and b%x==0

    For example:
    >>> gcd(3, 0)
    3
    >>> gcd(12, 8)
    4
    >>> gcd(24, 18)
    6

    Function uses Euclid's algorithm implemented recursively.
    """
    if a==0 or b==0:
        return max(a,b)
    else:
        x=max(a,b)
        y=min(a,b)
        return gcd(y,x%y)
        


def num_decimal_digits(n):
    """Counts the number of decimal digit of 
    a positive integer.

    Params: non-negative integer n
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

    """
    if n<10:
        return 1
    else:
        return 1+num_decimal_digits(n//10)

def binary_search(x, seq, a=None, b=None):
    """Finds index of value in sorted list.
    
    Params : x, any value
             seq, sorted sequence (in non-decreasing order),
             a, optional integer a >= 0  (set to 0 if a==None)
             b, optional integer b <= len(seq)  (set to len(seq) if b==None)
    Returns: index i such that a <= i <=b with seq[i] = x
             or None of no such index exists
    
    For example:
    >>> binary_search(3, range(1, 10))
    2
    >>> binary_search(24, [1, 2, 2, 10, 20, 24, 30, 37, 50])
    5
    >>> binary_search(100, range(100)) is None
    True

    Function runs in O(log n) with n=len(seq) by recursive implementation of
    binary search.
    """
    if a is None:
        a=0
    if b is None:
        b=len(seq)-1
    if a>b:
        return None
    middle=(a+b)//2
    if seq[middle]==x:
        return middle
    if seq[middle]>x:
        return binary_search(x, seq, a, middle-1)
    else:
        return binary_search(x, seq, middle+1, b)
    return None

def summation(seq):
    """Sums all elements of a sequence.

    Params : seq, sequence of numbers
    Returns: seq[0] + ... + seq[len(n)-1]

    For example
    >>> summation([1, 4])
    5
    >>> summation([1, -1, 1, -1, 1])
    1
    >>> summation([12, 6, 2, 4])
    24
    >>> summation([])
    0

    """
    if len(seq)==0:
        return 0
    else:
        return seq[0]+summation(seq[1:])

def palindrome(seq):
    """Checks wether a sequence is a palindrome.

    Params : seq, any sequence
    Returns: True if for all i in range(len(seq))//2, seq[i]==seq[-i];
             otherwise False

    For example:
    >>> palindrome('anna')
    True
    >>> palindrome('python')
    False
    >>> palindrome('')
    True
    >>> palindrome('racecar')
    True
    >>> palindrome('racecars')
    False

    """
    if len(seq)==0 or len(seq)==1:
        return True
    if seq[0]!=seq[-1]:
        return False
    else:
         palindrome(seq[1:len(seq)-2])
    return True


# Task 2: Disjoint 

def disjoint_direct(lst1, lst2):
    """Checks whether two lists have no element in commmon.

    Params : two lists, lst1 and lst2
    Returns: True if there is no element x such that x in lst1 and x in lst2;
             False otherwise
    
    For example:
    >>> disjoint([1, 2, 3], [4, 5, 6])
    True
    >>> disjoint([1, 2, 3], [3, 4, 5])
    False
    >>> disjoint([3, 1, 2], [4, 8, 5, 7, 3])
    False
    >>> disjoint([1, 2, 3], [])
    True
    >>> disjoint([], [4, 5, 6])
    True
    >>> disjoint([], [])
    True

    The worst-case computational complexity is O(n^2)
    where n = len(lst1) + len(lst2) is the combined length of
    both input lists.

    This is because in the worst case (when the lists are disjoint),
    the function checks all pairs (i, j) with i over lst1 and j over lst2,
    performing len(lst1) * len(lst2) comparisons. Since
    len(lst1) * len(lst2) ≤ ((len(lst1) + len(lst2))^2) / 4 = O(n^2),
    the runtime is O(n^2).
    """

    if len(lst1)==0 or len(lst2)==0:
        return True
    
    for i in range(len(lst1)):
        for j in range(len(lst2)):
            if lst1[i]==lst2[j]:
                return False
    return True

def disjoint(lst1, lst2):
    """Checks whether two lists have no element in commmon.

    Params : lst1, any list
             lst2, any list
    Returns: True if there is no element x such that x in lst1 and x in lst2;
             False otherwise
    
    For example:
    >>> disjoint([1, 2, 3], [4, 5, 6])
    True
    >>> disjoint([1, 2, 3], [3, 4, 5])
    False
    >>> disjoint([3, 1, 2], [4, 8, 5, 7, 3])
    False
    >>> disjoint([1, 2, 3], [])
    True
    >>> disjoint([], [4, 5, 6])
    True
    >>> disjoint([], [])
    True


    The computational complexity of the function for n = len(lst1) + len(lst2) is

    - O(n log n) in the best case where the smallest elements are equal
      (the recursion stops immediately), because sorting both lists still takes
      O(len(lst1) log len(lst1) + len(lst2) log len(lst2)) = O(n log n).

    - O(n^2) in the worst case where the lists are disjoint (or the common
      element appears only at the very end), because after sorting the function
      repeatedly calls itself with slices such as lst1[1:] or lst2[1:].
      Creating a slice copies a list segment, and the total cost of these copies
      over all recursive calls is quadratic.

    This is because the lists are sorted first, and then the recursive part uses
    slicing, which dominates the worst-case running time in Python.

    Note: In this implementation, the lists are re-sorted in every recursive call,
    and each recursive step uses slicing (lst1[1:], lst2[1:]) which creates new lists.
    Therefore, the actual runtime can be significantly worse than the intended
    "sort once + linear scan" approach.

    """
    lst1 = sorted(lst1)
    lst2 = sorted(lst2)
    
    if len(lst1)==0 or len(lst2)==0:
        return True
    
    if lst1[0]==lst2[0]:
        return False
    
    if lst1[0]<lst2[0]:
        return disjoint(lst1[1:], lst2)
    
    if lst1[0]>lst2[0]:
        return disjoint(lst1, lst2[1:])

    return True


# Task 3: Majority Element

def majority_element_direct(seq):
    """Finds the proper majority value in a sequence if it exists.

    Params : any sequence seq
    Returns: value x such that seq.count(x) > len(seq) / 2
             or None if no such value exists

    For example:
    >>> majority_element_direct([1])
    1
    >>> majority_element_direct([1, 2]) is None
    True
    >>> majority_element_direct([1, 2, 1, 3, 1])
    1
    >>> majority_element_direct([1, 2, 1, 3]) is None
    True
    >>> majority_element_direct([]) is None
    True
    
    Assuming the worst case of 

    seq = [o1, o2, ..., oK, x, ... , x] 
    
    where o1, ..., oK are n//2 values distinct from the 
    majority element x, which is repeated n//2+1 times,
    the computational complexity of the function is
    O(n^2).
    
    This is because in the worst case, the loop iterates n/2 + 1 times (approx O(n)). 
    For each iteration, the count method requires O(n) time. 
    Therefore, the total time complexity is O(n^2).
    """
    for x in seq:                            # O(n)   #up to n iterations   
        if seq.count(x) > len(seq) / 2:      # O(n)    
            return (x)                       # O(1)
    return None                              # O(1)


def majority_element(seq):
    """Finds the proper majority value in a sequence if it exists.

    Params : any sequence seq
    Returns: value x such that seq.count(x) > len(seq) / 2
             or None if no such value exists

    For example:
    >>> majority_element([1])
    1
    >>> majority_element([1, 2]) is None
    True
    >>> majority_element([1, 2, 1, 3, 1])
    1
    >>> majority_element([1, 2, 1, 3]) is None
    True
    >>> majority_element([]) is None
    True

    Algorithm is based on the key insight: if there is a majority element x of
    whole sequence, it has to be also majority element of one half of the sequence.
    
    This leads to the self-reduction:

    majority(seq) = None      if n == 0
                  = seq[0]    if n == 1
                  = left      if left!=None and seq.count(left) > n / 2
                  = right     if right != None and seq.count(right) > n / 2
                  = None      otherwise
    
    where left = majority(seq[:n//2]) and right = majority(seq[n//2:])
     

    The computational complexity is ? where
    n = len(seq).

    For n = 2^d for some non-negative integer d
    - The recursion depth is d = log₂ n
    - The number of calls at depth i 2^i calls
    - Each call at depth i receives a sequence of length = n / 2^i
    - An individual call at depth i (excluding cost of subcalls)
      therefore has cost = Θ(n / 2^i)       #seq.count(x)
    - Total cost at depth i is 2^i · (n / 2^i) = Θ(n)
    - Overall cost is Θ(n log n)
    """
    n = len(seq)                                          # O(1)
    if n == 0:                                            # O(1)
        return None                                       # O(1)
    if n == 1:                                            # O(1)
        return seq[0]                                     # O(1)

    left = majority_element(seq[:n//2])                   # T(n/2) + O(n)  (חיתוך הרשימה)
    right = majority_element(seq[n//2:])                  # T(n/2) + O(n)

    if left != None and seq.count(left) > len(seq)/2:     # O(n)
        return left                                       # O(1)
    if right != None and seq.count(right) > len(seq)/2:   # O(n)
        return right                                      # O(1)
    return None                                           # O(1)


# Task 4: Efficient Max Sum Prefix

def max_sum_prefix(seq):
    """Identifies sequence prefix with maxium sum.
    
    Params : seq, non-empty sequence of numbers
    Returns: non-empty prefix of seq with maximum sum,
             (the shortest in case several prefixes have
             the same sum)

    For example:
    >>> max_sum_prefix([2, -1, 2, -2])
    [2, -1, 2]
    >>> max_sum_prefix([2, -3, 10, -2, -1, 2, -3])
    [2, -3, 10]
    >>> max_sum_prefix([-1, -2, -3])
    [-1]
    >>> max_sum_prefix([1, 2, 3])
    [1, 2, 3]

    The function's computational complexity is O(n^2) in both the best and the worst case.
    This is because the loop runs about n times. In iteration i, the expression seq[:i] creates
    a new slice of length i (O(i)), and sum(...) scans i elements to compute the sum (O(i)).
    Therefore each iteration costs O(i). Summing over all iterations gives
    O(1) + O(2) + ... + O(n) = O(n^2).
    """
    res = seq[:1]                    # O(1)
    for i in range(2, len(seq)+1):   # O(n)
        if sum(res) < sum(seq[:i]):  # O(i) per iteration (worst-case O(n))
            res = seq[:i]            # O(i) (worst-case O(n))
    return res                       # O(1)


def max_sum_prefix_linear(seq):                                 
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
    >>> max_sum_prefix([1, 2, 3])
    [1, 2, 3]

    The function's computational complexity is O(n) in the best
    and in the worst case because the sequence is scanned once. Each iteration
    updates a running sum and compares it to the best sum so far, both in O(1) time.
    At the end we return a single slice of the best prefix, which costs O(k) where
    k <= n, so the overall complexity is O(n).
    """
    running_sum = seq[0]                           # O(1)
    best_sum = seq[0]                              # O(1)
    best_end = 1                                   # O(1)

    for i in range(1, len(seq)):                   # O(n)
        running_sum += seq[i]                      # O(1)
        if running_sum > best_sum:                 # O(1)
            best_sum = running_sum                 # O(1)
            best_end = i + 1                       # O(1)

    return seq[:best_end]                          # O(k) where k = best_end <= n

if __name__=='__main__':
    import doctest
    doctest.testmod(verbose=True)