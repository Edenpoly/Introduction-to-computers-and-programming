"""Template for the main Python module to be implemented in the Week 5 lab
and as homework. Copy or rename this file to 'lab5.py', i.e., drop the suffix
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
student_id2 = ""
student_id3 = ""

# Task 1: Argument Search and Selection Sort
#
# Add a correct implementation in place of the pass statement of argmin
# Extend the docstring of argmin and selection_sort by probiding (further)
# examples.

def argmin(seq):
    """Returns the first index where a sequences has its minimum value.

    Input : Non-empty sequence of mutually comparable elements
    Output: Smallest index i such that seq[i]<=seq[j] for all j in range(n)
            
    For example:
    >>> argmin([1, 5, 3, 9, 2])
    0
    >>> argmin([10, 4, 20, 6, 3]) 
    4
    >>> argmin(['z', 'a', 'b', 'a'])
    1
    >>> argmin([5])
    0
    >>> argmin([30, 70, 1, 6])
    2
    """
    min_value = seq[0]
    min_index = 0
    for i in range(1, len(seq)):
        if seq[i] < min_value:
            min_value = seq[i]
            min_index = i
    return min_index    


def selection_sort(lst):
    """Sorts a list via algorithm Selection Sort.

    List is sorted in-place.

    Parameters : lst, list of comparable elements
    Side-Effect: lst permuted (re-ordered) such that
                 lst[i] <= lst[i+1] for i in range(n-1)

    For example:
    >>> lst1 = [30, 2, 4, -1, 10]
    >>> selection_sort(lst1)
    >>> lst1
    [-1, 2, 4, 10, 30]
    >>> lst2 = [1, 10, 37, 40, 100]
    >>> selection_sort(lst2)
    >>> lst2
    [1, 10, 37, 40, 100]
    >>> lst3 = [80, 52, 49, 7, 2]
    >>> selection_sort(lst3)
    >>> lst3
    [2, 7, 49, 52, 80]
    >>> lst4 = []
    >>> selection_sort(lst3)
    >>> lst4
    []
    >>> lst5 = ['a', 'c', 'y', 'm', 'w']
    >>> selection_sort(lst5)
    >>> lst5
    [a, c, m, w, y] 
    """

    for i in range(len(lst)):
        j = argmin(lst[i:]) + i
        lst[i], lst[j] = lst[j], lst[i]

# Task 2: Problem solving via sorting

def lab_grade(lst):
    """Computes the overall lab grade of a student based on her individual
    lab grades.

    Input : List of grades (lst)
    Output: Mean value of all but the two lowest grades

    For example:
    >>> lab_grade([100, 100, 0, 75, 75, 50, 45, 100, 90, 75, 100, 75])
    84
    """
    num = len(lst)
    if num < 3:
        if num == 0:
            return 0
        return round(sum(lst) / num)

    sorted_grades = sorted(lst)
    grades_to_average = sorted_grades[2:]
    total_score = sum(grades_to_average)
    num_grades = len(grades_to_average)
    return round(total_score / num_grades)
    


def median(seq):
    """Computes the median value of a sequence of numbers.

    Params : seq, a sequence of numbers
    Returns: the smallest value m such that at least half of the given numbers
             are less or equal to m

    For example:    
    >>> median([3, 10, 4])
    4
    >>> median([-10, -20, 50, 1000])
    -10
    >>> median([-1, 1])
    -1
    >>> median([-1, -1, 2])
    -1
    >>> median([1])
    1
    """
    num = len(seq)
    if num == 0:
        return None
    sorted_seq = sorted(seq)
    median_index = (num - 1) // 2
    return sorted_seq[median_index]    
    
    
def is_permutation(seq1, seq2):
    """Tests if one sequence is a permutation of another.

    Params : seq1, any sequence
             seq2, any sequence
    Returns: bool (True if seq1 is a permutation of seq2, False otherwise)

    For example:
    >>> is_permutation([1, 2, 3], [3, 2, 1])
    True
    >>> is_permutation('abc', 'cab')
    True
    >>> is_permutation('aabc', 'cab')
    False
    >>> is_permutation('abc', 'ccab')
    False
    >>> is_permutation('aabc', 'ccab')
    False
    >>> is_permutation(range(100), range(99, -1, -1))
    True
    """
    return len(seq1) == len(seq2) and sorted(seq1) == sorted(seq2)


# Task 3: Specifications 
#
# Add the detailed input/output description as well a correct function body
# for each of the functions

def is_ordering(lst):
    """Checks whether an input list represents a permutation.

    Params : lst, list of integers
    Returns: bool (True if lst is an ordering of 0..n-1, False otherwise)

    >>> is_ordering([0, 2, 1])
    True
    >>> is_ordering([0, 2, 1, 4])
    False
    >>> is_ordering([4, 3, 1, 2])
    False
    >>> is_ordering([3, 2, 0, 1])
    True
    """
    n = len(lst)
    return sorted(lst) == list(range(n)) 


def contains_duplicates(seq):
    """Checks whether input sequence contains duplicate entries.

    Params : seq, any sequence of mutually comparable elements
    Returns: bool (True if the sequence contains duplicates, False otherwise)

    >>> contains_duplicates('abc')
    False
    >>> contains_duplicates('aa')
    True
    >>> contains_duplicates([1, 2, 3])
    False
    >>> contains_duplicates([1, 1])
    True
    >>> contains_duplicates('')
    False
    """
    sorted_seq = sorted(seq)
    num = len(sorted_seq)
    for i in range(num - 1):
        if sorted_seq[i] == sorted_seq[i+1]:
            return True
    return False   

def is_sorted(seq, order=None):
    """Checks whether input sequence is non-decreasing if traversed in given order.

    Params : seq, any sequence of mutually comparable elements
             order, optional list of indices (permutation) or None
    Returns: bool (True if the sequence is non-decreasing 
             when traversed according to the order, False otherwise)

    For example:
    >>> is_sorted([1, 2, 10])
    True
    >>> is_sorted([10, 1, 5])
    False
    >>> is_sorted([10, 1, 5], [1, 2, 0])
    True
    """
        
    n = len(seq)
    if n <= 1:
        return True
    if order is None:
        for i in range(n - 1):
            if seq[i] > seq[i+1]:
                return False
        return True
    else:
        for i in range(len(order) - 1):
            current_val = seq[order[i]]
            next_val = seq[order[i+1]]
            if current_val > next_val:
                return False
        return True                        

# Task 4: Sort Keys
def get_row_sum(item):
    """Calculates the sum of elements in a single row."""
    return sum(row)
def sorted_by_sum(tab):
    """Sorts table according to sum of row entries.

    Parameter: table (tab) containing numbers
    Returns  : copy of tab with rows reordered such
               that sums of rows are non-decreasing

    For example:
    >>> table = [[1, 11], [5, 1], [2, 8]]
    >>> sorted_by_sum(table)
    [[5, 1], [2, 8], [1, 11]]
    """
    return sorted(tab, key=get_item_sum)

def longest_word(string):
    """Finds longest word in input string.

    For example:
    >>> longest_word('In the morning he liked to drink coffee')
    'morning'
    """
    words = string.split()
    return max(words, key=len)


def count_distinct(word):
    """Calculates the number of distinct letters in a word."""
    return len(set(word))
    

def most_distinct_letters(word_seq):
    """Finds string in sequence with largest number of distinct characters.

    For example:
    >>> most_distinct_letters(['morning', 'afternoon', 'evening', 'night'])
    'afternoon'
    >>> most_distinct_letters(['seeview', 'waiter'])
    'waiter'
    """
    return max(word_seq, key=count_distinct)


def sorted_by_column(table, col):
    """Sorts table according to specified column.

    For example:
    >>> student_data = [
    ...    ('john', 'smith', 75),
    ...    ('jane', 'taylor', 45),
    ...    ('jane', 'singer', 80),
    ...    ('dave', 'miller', 90)]
    >>> sorted_by_column(student_data, 1)
    [('dave', 'miller', 90), ('jane', 'singer', 80), ('john', 'smith', 75), ('jane', 'taylor', 45)]
    >>> sorted_by_column(student_data, 2)
    [('jane', 'taylor', 45), ('john', 'smith', 75), ('jane', 'singer', 80), ('dave', 'miller', 90)]
    """
    def get_column_value(record):
        return record[col]
    return sorted(table, key=get_column_value)

#### Task 4.2
# Here add a new function declaration with documentation
# for the function _sort_ described in the lab sheet.
####


# Task 5: Argsort

def argsort(lst):
    """Computes index ordering (permutation) corresponding to 
    non-decreasing sequence.

    Parameters  : ?
    Return      : ?

    Leaves the original list unchanged.

    >>> lst1 = [30, 2, 4, -1, 10]
    >>> argsort(lst1)
    [3, 1, 2, 4, 0]
    >>> lst1
    [30, 2, 4, -1, 10]
    >>> lst2 = [-1, -2, -3, -4]
    >>> argsort(lst2)
    [3, 2, 1, 0]
    """
    pass

def reordered(lst, order):
    """Produces a reordered copy of input list by applying permutation.

    Parameters: ?
    Returns   : ?

    Causes no side-effects, in particular leaves lst unchanged.

    >>> reordered([4, 2, 3], [1, 2, 0])
    [2, 3, 4]
    >>> students = ['smith', 'taylor', 'singer', 'miller']
    >>> grades = [75, 45, 80, 90]
    >>> reordered(students, argsort(grades))
    ['taylor', 'smith', 'singer', 'miller']
    """
    pass


if __name__=='__main__':
    import doctest
    doctest.testmod(verbose=True)