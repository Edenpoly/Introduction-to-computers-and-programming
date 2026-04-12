"""Template for the Python script to be implemented in the Week 6 lab
and as homework. Copy or rename this file to 'timing.py', i.e., drop the suffix
'_template' and add your team's information as string variables below.

Only start working on this file once you are done with lab6.py.
Also make sure that you have matplotlib installed. You can check this
by running 'pip3 list' from your operating systems command line or
in the terminal window of vscode.
"""

student_id1 = "325755213"
student_id2 = "213030885"
student_id3 = "345880843"


from lab6 import print_table, without_iterated_outliers, mean, column_slice
from timeit import repeat
# from matplotlib import pyplot as plt

### Functions for measurement

def argmin(lst):                             
    n = len(lst)                             
    min_val, min_ind = lst[0], 0             
    for i in range(1, n):                    
        if lst[i] < min_val:                 
            min_val, min_ind = lst[i], i    
    return min_ind                       

def selection_sort(lst):
    n = len(lst)
    for i in range(n):
        j = argmin(lst[i:]) + i
        lst[i], lst[j] = lst[j], lst[i]

def insert(k, lst):
    """
    accepts  : list lst of length n>k>=0 of comp. elements
               such that lst[:k] is sorted
    post-cond: lst[:k+1] is sorted
    """
    j = k
    while j > 0 and lst[j - 1] > lst[j]:
        lst[j - 1], lst[j] = lst[j], lst[j - 1]
        j = j - 1

def insertion_sort(lst):
    """
    accepts  : list lst of length n of comp. elements
    post-cond: lst has same elements as on call but
               for all i in range(1,n), lst[i-1]<=lst[i]
    """
    for i in range(1, len(lst)):
        insert(i, lst)

def repeat_across_input_sizes(stmt, ns, number=1, reps=1000):
    """Repeatedly measures execution time of statement accross a range of input sizes.

    Params : stmt, string of Python statement to be timed
             ns, sequence of input sizes for which stmt shall be timed
             number, number of times the statement is run
             reps, number of times the timing is repeated
    Returns: table of m times reps floats where m is the number of input sizes
             containing in each row the reps timing results

    For each timing experiment the following Python variables are provided for testing purposes:
    - n, the input size
    - r, a random integer between 0 and n-1 (included)
    - lst1, a list with numbers 0 to n-1 (increasing order)
    - lst2, a list with numbers -1 to -n (decreasing order)
    - set1, a set with numbers 0 to n-1

    Statements can refer to these variable names.
    For example: n-1 in lst1
    """
    times = []
    for n in ns:
        setup = f'from random import randint; n={n}; \
            lst1=list(range({n})); lst2=list(range(-1, {-n}-1, -1)); set1=set(range({n})); r=randint(0, {n}-1)'
        times.append(repeat(stmt, setup=setup, number=number, globals=globals(), repeat=reps))
    return times

### Functions for Task 3

# Add here reusable functions for measuring for aggregeating the measurements for an 
# individual statement and for the generation of the table of a group of statements

def aggregate_rows(times):
    no_outliers = map(without_iterated_outliers, times)
    return list(map(mean, no_outliers))

def statement_times(statements, ns, reps=1000):
    ret = []
    for i in range(len(statements)):
        repeat_statement = repeat_across_input_sizes(statements[i], ns, reps)
        ret.append(repeat_statement)
    return list(map(aggregate_rows, ret))



### Functions for Task 4

# Add here function(s) for plotting the measured computational complexities
# for a group of statements


### Main Script

if __name__ == '__main__':
    basic_statements = ['len(lst1)', 'lst1[0]', 'lst1[0]=-1']
    creation_statements = ['list(range(n))', 'set(range(n))', 'range(n)']
    containment_statements = ['0 in lst1', 'n-1 in lst1', '0 in set1', 'n-1 in set1']
    deletion_statements = ['lst1.pop(0)', 'lst1.pop(-1)', 'set1.remove(0)', 'set1.remove(n-1)']
    addition_statements = ['lst1.append(n)', 'lst1.insert(0, -1)', 'set1.add(-1)', 'set1.add(n)']
    sorting_statements = ['lst1.sort()', 'lst2.sort()', 'selection_sort(lst1)', 'selection_sort(lst2)', 'insertion_sort(lst1)', 'insertion_sort(lst2)']
    
    # Add here instruction to generate measurement tables, print them to screen and 
    # file 'timing.txt', as well as to generate plots.
    # Try to avoid code duplication by adding reusable functions to the block reserved
    # for Tasks 3 and 4 above

    ns = range(100, 1001, 20)
    ns_sorting = range(100, 501, 20)
    with open('timing.txt', 'w') as f:
        print("Measuring Basic Statements...")
        a = statement_times(basic_statements, ns)
        print_table(a, row_ids=basic_statements, col_ids=list(ns))
        print_table(a, row_ids=basic_statements, col_ids=list(ns), file=f)
        print("\n", file=f) 

        print("Measuring Creation Statements...")
        b = statement_times(creation_statements, ns)
        print_table(b, row_ids=creation_statements, col_ids=list(ns))
        print_table(b, row_ids=creation_statements, col_ids=list(ns), file=f)
        print("\n", file=f)

        print("Measuring Containment Statements...")
        c = statement_times(containment_statements, ns)
        print_table(c, row_ids=containment_statements, col_ids=list(ns))
        print_table(c, row_ids=containment_statements, col_ids=list(ns), file=f)
        print("\n", file=f)

        print("Measuring Deletion Statements...")
        d = statement_times(deletion_statements, ns)
        print_table(d, row_ids=deletion_statements, col_ids=list(ns))
        print_table(d, row_ids=deletion_statements, col_ids=list(ns), file=f)
        print("\n", file=f)

        print("Measuring Addition Statements...")
        e = statement_times(addition_statements, ns)
        print_table(e, row_ids=addition_statements, col_ids=list(ns))
        print_table(e, row_ids=addition_statements, col_ids=list(ns), file=f)
        print("\n", file=f)

        print("Measuring Sorting Statements (this might take a while)...")
        f_data = statement_times(sorting_statements, ns_sorting, reps=100)
        print_table(f_data, row_ids=sorting_statements, col_ids=list(ns_sorting))
        print_table(f_data, row_ids=sorting_statements, col_ids=list(ns_sorting), file=f)


#    a = statement_times(basic_statements,range(100,1001,20))
#    print_table(a, row_ids=basic_statements, col_ids=range(100,1001,20))
#    b = creation_statements (creation_statements,range(100,1001,20))
#    print_table(b, row_ids=basic_statements, col_ids=range(100,1001,20))
   