"""Template for the main Python module to be implemented in the Week 4 lab
and as homework. Copy or rename this file to 'lab4.py', i.e., drop the suffix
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

student_id1 = "325755213"

# Task 1

def take_every(k, seq):
    """Performs subselection of a sequence that only contains
    every k-th item.

    Params : k, positive integer
             seq, any Sequence
    Returns: list that contains first and then every k-th element of seq 

    >>> take_every(2, [1, 2, 3, 4, 5])
    [1, 3, 5]
    >>> take_every(3, range(1, 9))
    [1, 4, 7]
    >>> take_every(2, 'What is going on?')
    ['W', 'a', ' ', 's', 'g', 'i', 'g', 'o', '?']

    The computational complexity of the function is O(n//k),
    which is O(n), e.g., for k==1.
    """
    
    lst=[]
    for element in range (0,len(seq), k):
        lst.append(seq[element])
    return lst


        #new_seq=list(seq[0:len(seq):k])
        #lst.append(new_seq)
        


def deltas(seq):
    """Transforms list of numbers into list of consecutive differences.

    Params : any sequence of floats of length n
    Returns: list of the n-1 consecutive differences between elements
             of seq, i.e., seq[i] - seq[i-1] for all i in range(1, n)

    For example:
    >>> deltas([1, 2, 3])
    [1, 1]
    >>> deltas([-1, 1, -1])
    [2, -2]

    The computational complexity of the function is O(n) because
    appending at the end of a list is an O(1) cost operation.
    """

    lst = []
    for i in range(len(seq) - 1):
        lst.append(seq[i+1] - seq[i])
    
    return lst



def elementwise_max(seq1, seq2):
    """Creates list of element-wise maxima of two sequences.

    Params : Sequences of floats seq1 and seq of equal length
             n = len(seq1) = len(seq2)
    Returns: list of n maximum elements for each index position

    For example:
    >>> elementwise_max([1, 2, 3, 4], [2, 2, 2, 2])
    [2, 2, 3, 4]
    >>> elementwise_max([10, 20, 30], [float('inf'), float('inf'), float('inf')])
    [inf, inf, inf]

    The computational complexity is O(n).
    """
    lst = []
    for i in range(len(seq1)):
        if seq1[i] > seq2[i]:
            lst.append(seq1[i])
        elif seq2[i] >= seq1[i]:
            lst.append(seq2[i])
    return lst        




def count_greater_than(x, coll):
    """Counts number of elements above given threshold.

    Params : x, any float threshold
             coll, any collection of floats
    Returns: an integer, corresponding to the number of elements
             in coll that are greater than x

    For example:
    >>> count_greater_than(5, [4, 5, 9, 10])
    2
    >>> count_greater_than(float('-inf'), [])
    0
    >>> count_greater_than(0, {-100, 1, -2})
    1
    """
    count = 0
    for iteam in coll:
        if x < iteam:
          count = count + 1
    return count        


# Task 2

def integer_from_digits(digits, base=10):
    """Computes integer value from place / value representation.

    Params : digits, list of integers d_k, d_k-1, ..., d_0 with d_i
             base (default 10), integer such that all digits in range(base)
    Returns: integer value d_0 + d_1*base + d_2*base**2 + ... + d_k*base**k

    For example:
    >>> integer_from_digits([3, 4, 5])
    345
    >>> integer_from_digits([1, 1, 0, 1], base=2)
    13
    >>> integer_from_digits([1, 5, 2], base=8)
    106
    """
    currentPow = len(digits)
    result = 0
    for i in range(len(digits)):
        result = result + digits[i] * pow(base, currentPow-1)
        currentPow = currentPow - 1
    return result

from math import gcd

def fraction_from_digits(digits, base=10):
    """Computes fraction from place / value representation.

    Params : digits, list d_-1, d_-2, ..., d_-r
             base (default 10), integer such that all digits in range(base)
    Returns: co-prime integers n, m such that n / m = d_-1 * base^-1 + ... d_-r * base^-k

    Co-prime means that gcd(n, m) is 1, i.e., the fraction is normalised.

    For example:
    >>> fraction_from_digits([5])
    (1, 2)
    >>> fraction_from_digits([0, 1, 1], base=2)
    (3, 8)
    >>> fraction_from_digits([1, 4], base=8)
    (3, 16)
    """
    currentPow = len(digits)
    up_result = 0
    for i in range(len(digits)):
        up_result = (up_result + digits[i] * pow(base, currentPow-1))
        currentPow = currentPow - 1
    denominator = pow(base, len(digits))
    common = gcd(up_result, denominator)
    return (up_result // common, denominator // common)


digit_symbols = '0123456789ABCDEF'

def fraction_from_radix_string(string, base=10):
    """Computes fraction from place/value string.

    Params. : string, string that contains a number of digit symbols
                  followed by the synbol '.'
                  followed by a number of digit symbols
              base (default=10), int in range(1, 17) such that all digit symbols
                  have a numerical value less than base
    Returns : co-prime integers n, m such that n / m is the 
              numerical value described by string

    The numerical values of symbols 'A',...,'F' are 10,...,15

    For example:
    >>> fraction_from_radix_string('10.5')
    (21, 2)
    >>> fraction_from_radix_string('101.101', base=2)
    (45, 8)
    >>> fraction_from_radix_string('A.F', base=16)
    (175, 16)
    """
    int_str, frac_str = string.split('.')
    int_digits = [digit_symbols.index(Character) for Character in int_str]
    frac_digits = [digit_symbols.index(Character) for Character in frac_str]
    integer = integer_from_digits(int_digits, base)
    frac_num, frac_denominator = fraction_from_digits(frac_digits, base)
    final_num = integer * frac_denominator + frac_num
    final_denominator = frac_denominator
    return (final_num, final_denominator)



# Task 3

def integer_digits(n, base=10):
    """Computes the digits of a positive integer.
    
    Params: n, integer that represents numerator
            base (default 10), base according to which digits are supposed to be produced

    Returns: list of integers [d_k, ..., d_0] such that 
             d_k * 2**k + d_k-1 * 2**k-1 + ... + d_0 = num // denum

    For example:
    >>> integer_digits(101)
    [1, 0, 1]
    >>> integer_digits(10, base=2)
    [1, 0, 1, 0]
    >>> integer_digits(260, base=16)
    [1, 0, 4]
    >>> integer_digits(80, base=8)
    [1, 2, 0]
    """
    lst=[]
    num = n
    sheerit = 0
    while (num > 0):
        sheerit = num % base
        num = num // base
        lst.insert(0, sheerit)

    return lst


def fractional_digits(num, denum, base=10, digits=10):
    """Computes the digits of the fractional part of an integer ratio.
    
    Params : num, integer that represents numerator
             denum, integer >= num that represents denominator 
             base (default 10), base according to which digits are supposed to be produced,
             max_digits (default 10), positive integer representing the maximum number of 
                 digits to produce
    Returns: list of integers [d_-1, ..., d_-l] such that 
             (num % denum) // denum = d_-1 * base**-1 + d_-2 * base**-2 + ... 
             and -l = max_digtis or (num % denum) // denum = d_-1 * base**-1 + ... + d_-k * base**-l 
    
    For example:
    >>> fractional_digits(2, 8)
    [2, 5]
    >>> fractional_digits(2, 8, base=2)
    [0, 1]
    >>> fractional_digits(4, 5, base=16, digits=4) # 4*16 = 64, 64 // 16 = 4
    [12, 12, 12, 12]
    """
    lst=[]
    number = num
    sheerit = 0
    iterations = 0
    while (num > 0 and iterations < digits):
        iterations = iterations + 1
        temp = num * base
        num = temp % denum
        sheerit = temp // denum
        lst.append(sheerit)
    return lst

    

def radix_string(num, denum=1, base=10, max_digits=10):
    """Computes place-value string representation of integer ratio.

    Params: num, integer that represents numerator
            denum, integer that represents denominator 
            base (default 10), base according to which digits are supposed to be produced
            max_digits (default 10), positive integer representing the maximum number of 
                 fractional digits to produce

    Returns: string with symbols d_k, ... d_0.d_-1, ..., d_l
                such that num / denum = 2^k base**k + ... + d_0 + d_-1 * base**-1 + ...
                l = max_digits or 
                num / denum = d_k*base**k + ... + d_0 + d_-1 * base**-1 + ... + d_-l * base**-l

    The numerical values of symbols 'A',...,'F' are 10,...,15.

    For example:
    >>> radix_string(2)
    '2.0'
    >>> radix_string(-2, base=2)
    '-10.0'
    >>> radix_string(2, 4)
    '.5'
    >>> radix_string(5, 4)
    '1.25'
    >>> radix_string(21, 16, base=2)
    '1.0101'
    >>> radix_string(31, 3, base=16, max_digits=2)
    'A.55'
    """

    digit_symbols = '0123456789ABCDEF'
    result = ""
    isNegative = num / denum < 0
    if isNegative:
        result+="-"
    num = abs(num)
    denum = abs(denum)  

    if (num >= denum):
        whole = num // denum
        left = num % denum
        digits = integer_digits(whole, base)
        for d in digits:
            result += digit_symbols[d]
        left = num - whole * denum
        if (left == 0):
            result+=".0"
        else:
            result+="."
            frac_list = fractional_digits(left,denum,base,max_digits)
            for d in frac_list:
                result += digit_symbols[d]
    else:
        result+="."
        frac_list = fractional_digits(num,denum,base,max_digits)
        for d in frac_list:
            result += digit_symbols[d]

    return result




# Task 4

def row_sums(tab):
    """Computes the sum of all rows of a table.
    
    Params : tab, table of floats, i.e., regular list of sequences of floats
    Returns: list of the row sums of tab

    For example:
    >>> tab = [[3, 9],
    ...        [1, 2],
    ...        [-7, 3]]
    >>> row_sums(tab)
    [12, 3, -4]
    """
    pass

def transposed(tab):
    """Creates transposition of table where rows become columns
    and vice versa.

    Params : tab, table, i.e., regular list of list, with m
             rows and n columns
    Returns: new table (transp) with n rows and m columns
             such that transp[i][j]==tab[j][i] for all 
             i in range(m) and j in range(n)
    
    For example:
    >>> tab1 = [[1, 2, 3], 
    ...         [4, 5, 6]]
    >>> transposed(tab1)
    [[1, 4], [2, 5], [3, 6]]
    >>> tab2 = [[1, 2],
    ...         [3, 4],
    ...         [5, 6]]
    >>> transposed(tab2)
    [[1, 3, 5], [2, 4, 6]]
    >>> transposed([])
    []
    """
    pass

def column_sums(tab):
    """Computes the sum of all columns of a table.
    
    Params : tab, table of floats, i.e., regular list of sequences of floats
    Returns: list of the column sums of tab

    For example:
    >>> tab = [[3, 9],
    ...        [1, 2],
    ...        [-7, 3]]
    >>> column_sums(tab)
    [-3, 14]
    >>> tab2 = [[1, 8, 0], [3, 2, 5]]
    >>> column_sums(tab2)
    [4, 10, 5]
    """
    pass

def aggregated(tab, start, end):
    """Aggregates a consecutive subset of table rows into a single row
    (containing the sum of the aggreted rows).

    Params : tab, table of floats with m rows
             start, integer less than m
             stop, integer between start and m
    Returns: new table aggr, with m - (stop-start) rows that contains
             the same rows as tab only the rows between start (inclusive)
             end stop (exclusive) replaced by their sum.
             
    For example:
    >>> tab = [[3, 9],
    ...        [1, 2],
    ...        [-7, 3]]
    >>> aggregated(tab, 1, 3)
    [[3, 9], [-6, 5]]
    >>> tab2 = [[1, 2, 3],
    ...         [4, 5, 6],
    ...         [7, 8, 9],
    ...         [10, 11, 12]]
    >>> aggregated(tab2, 0, 3)
    [[12, 15, 18], [10, 11, 12]]
    """
    pass




if __name__=='__main__':
    import doctest
    
    doctest.testmod(verbose=True)