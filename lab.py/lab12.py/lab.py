"""Template for the main Python module to be implemented in the Week 12 lab
and as homework. Copy or rename this file to 'lab12.py', i.e., drop the suffix
'_template' and add your team's information as string variables below.
"""

student_id1 = ""
student_id2 = ""

# Task 1

def cumulative_sum(numbers):
    """
    >>> cumulative_sum([1, 2, 3, 4])
    [1, 3, 6, 10]
    >>> cumulative_sum([1, -1, 1, -1])
    [1, 0, 1, 0]
    """
    pass

from math import inf

def bounded_sum(numbers, a=-inf, b=inf):
    """
    >>> bounded_sum([1, 2, 3, 4], 0, 1)
    4
    >>> bounded_sum([-100, 1, 100], -5, 5)
    1
    >>> bounded_sum([20, 5, 30], -inf, 10)
    25
    >>> bounded_sum([10, 1000], 0, inf)
    1010
    """
    pass

def outer(numbers):
    """
    Params : numbers, non-empty list of numbers
    Returns: n-times-n table with numbers[i]*numbers[j] in cell i, j

    For example:
    >>> outer([1, 2, 3])
    [[1, 2, 3], [2, 4, 6], [3, 6, 9]]
    >>> outer([1])
    [[1]]
    >>> outer([-1, 2])
    [[1, -2], [-2, 4]]
    """
    pass

# Task 2

class FiniteStack:
    """Stack with finite capacity.

    Defines the usual stack operations with the 
    differences that push does not have any effect
    if capacity limit reached.

    Capacity is provided on stack creation.

    For example:
    >>> stack = FiniteStack(5)
    >>> stack.capacity
    5
    >>> stack.size
    0
    >>> stack.push(1)
    >>> stack.push(2)
    >>> stack.push(3)
    >>> stack.push(4)
    >>> stack.push(5)
    >>> stack.push(6)
    >>> stack.push(7)
    >>> stack.size
    5
    >>> stack.pop()
    5
    >>> stack.pop()
    4
    """
    pass

# Task 3

class GridGraph:
    """Represents subgraphs of regular grid graph.

    For example
    >>> g = GridGraph(3, 3, [(0, 1), (1, 4)])
    >>> g == GridGraph(3, 3, [(0, 1), (1, 4)])
    True
    >>> g
    GridGraph(3, 3, [(0, 1), (1, 4)])
    >>> g.remove_edge(2, 5)
    >>> g == GridGraph(3, 3, [(0, 1), (1, 4)])
    False
    >>> g
    GridGraph(3, 3, [(0, 1), (1, 4), (2, 5)])
    >>> g.neighbours(1)
    [2]
    >>> g.grid_locations([0, 1, 2, 3, 4])
    [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1)]
    >>> g.vertex(1, 1)
    4
    >>> g.grid_neighbours(1)
    [0, 2, 4]
    >>> sorted(g.reachable(1))
    [1, 2]
    >>> g.shortest_path(0, 5)
    [0, 3, 4, 5]
    >>> g.shortest_path(0, 1)
    Traceback (most recent call last):
    ...
    ValueError: 1 not reachable from 0
    >>> g.add_edge(2, 5)
    >>> g
    GridGraph(3, 3, [(0, 1), (1, 4)])
    >>> g.shortest_path(0, 1)
    [0, 3, 4, 5, 2, 1]
    """

    pass


# Task 4

Employee = tuple[str, set[str]]
def selection(employees: list[Employee], requirements: set[str]):
    """Selects a smallest team that covers a required skill set.

    Params : list of available employees given by names and set of skills,
             set of skills required for project
    Returns: minimum length list of employee names that jointly 
             cover all required skills 

    For example:
    >>> emp1 = ('didi', {'product design', 'team management', 'marketing'})
    >>> emp2 = ('anna', {'product design', 'web services', 'Python'})
    >>> emp3 = ('ben', {'Python', 'marketing', 'databases'})
    >>> emp4 = ('ali', {'customer relations', 'team management'})
    >>> emp5 = ('tali', {'Python', 'databases', 'web design'})
    >>> selection([emp1, emp2, emp3, emp4, emp5],
    ... {'product design', 'team management', 'Python', 'web design'})
    ['didi', 'tali']
    """
    pass

if __name__=='__main__':
    import doctest
    doctest.testmod()