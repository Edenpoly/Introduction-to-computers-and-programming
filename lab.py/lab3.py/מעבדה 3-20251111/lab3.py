"""Template for the main Python module to be implemented in the Week 3 lab
and as homework. Copy or rename this file to 'lab3.py', i.e., drop the suffix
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
student_email1 = "eden.polyatsky2@gmail.com"

student_id2 = "324910660"
student_email2 = "dianashutvin@gmail.com"

###Task 1
def as_float(num_indices, lst):
    """Converts list elements at given indices to floats.

    Input : Collection of indices (num_indices) and list (lst)
    Output: New list (res) containing the elements of lst in the same order
            but with res[i]==float(lst[i]) for all i in num_indices

    Leaves input list unchanged.

    For example:
    >>> as_float({1}, ['age', '10'])
    ['age', 10.0]
    >>> lst = ['1', '2', '3']
    >>> as_float(range(3), lst)
    [1.0, 2.0, 3.0]
    >>> lst
    ['1', '2', '3']
    """
    res = []
    float_indices = set(num_indices)
    for i, element in enumerate(lst):
        if i in float_indices:
            res.append(float(element))
        else:
            res.append(element)
    return res


def scaled_list(lst, alpha):
    """
    Input : list with numeric entries (lst), scaling factor (alpha)
    Output: _new_ list (res) of same length with res[i]==lst[i]*alpha
            for all i in range(0, len(lst))

    Does not change the input list.

    For example:
    >>> lst=[1, 4, -1]
    >>> scaled_list(lst, 2.5)
    [2.5, 10.0, -2.5]
    >>> lst
    [1, 4, -1]
    """
    res = []
    for element in lst:
        new_element = element * alpha
        res.append(new_element)
    return res    


def elementwise_sum(a, b):
    """
    Input : two lists (a, b) with same number of numeric entries
    Output: new list (res) of same length with res[i]==r1[i]+r2[i]
            for all i in range(len(r1))

    For example:
    >>> elementwise_sum([100, -4, 10], [0, 3.5, -10])
    [100, -0.5, 0]
    """
    res = []
    for i in range(len(a)):
        res.append(a[i] + b[i])
    return res


###Task 2
# Replace this line with the definition of the function 'total'

def total(start, end, step=1):
    """Computes the sum of all integers from start to end (inclusive),
    increasing by the given step.

    Input: starting integer, ending integer (included), step (int, optional) increment value (default is 1)
    Output: int number of the total sum of the sequence.

    For example:
    >>> total(4, 6)            #4+5+6
    15
    >>> total(3, 13, 2)        # 3 + 5 + 7 + 9 + 11 + 13
    48
    >>> total(-3, -5, -1)      # (-3) + (-4) + (-5) 
    -12
    >>> total(-2,4,2)          # (-2) + 0 + 2 + 4
    4
    """
    if step > 0: 
         return sum(range(start,end+1 ,step))
    else:
        return sum(range(start, end-1, step))

###Task 3
def discard_down(hand, keep):
    """Discards cards from the end of hand until at most a specified number of cards
    are left.

    Input      : Hand of cards (hand) represented by string in format '[SUIT] [POINTS]'
                 Number of cards to keep (keep)
    Side effect: Removes cards from the end of [hand] until only [keep] cards are left
    Output     : All cards removed in the order they are discarded

    For example:
    >>> hand = ['spades king', 'hearts seven', 'spades jack', 'clubs ten']
    >>> discard_down(hand, 2)
    ['clubs ten', 'spades jack']
    >>> hand
    ['spades king', 'hearts seven']
    >>> hand2 = ['diamond nine', 'spades queen']
    >>> discard_down(hand, 4)
    []
    >>> hand2
    ['diamond nine', 'spades queen']
    """
    throw_cards=[]
    while len(hand) > keep:
          last=hand.pop ()
          throw_cards.append(last)
    return throw_cards     

def insert(card, hand):
    """
    >>> hand=['spades eight', 'spades seven', 'diamonds ace', 'clubs queen']
    >>> insert('diamonds queen', hand)
    >>> hand
    ['spades eight', 'spades seven', 'diamonds ace', 'diamonds queen', 'clubs queen']
    >>> hand2=['hearts queen', 'hearts ten', 'spades eight']
    >>> insert('diamonds king', hand2)
    >>> hand2
    ['hearts queen', 'hearts ten', 'spades eight', 'diamonds king']
    """
    new_suit, new_value = card.split()

    for i in range(len(hand)):
        existing_card = hand[i]
        existing_suit, existing_value = existing_card.split()

        if existing_suit == new_suit:
            hand.insert(i + 1, card)
            return
         
    hand.append(card)
       

    

###Task 4
#Replace this line with the definition of the function 'addition_table'

def addition_table(numbers, value):
    """Creates an addition table based on a list of numbers and a list of addends.

    Input:list of integers numbers, and value- ist/iterable of integers.
    Output:  List of rows where each row is numbers[i] + values[j]

    For example:

    >>> addition_table([3], range(2, 5, 2))
    [[5], [7]]
    >>> addition_table([5, 7], [-1, 1, 10])
    [[4, 6], [6, 8], [15, 17]]
    """
    new_lst=[]
    for i in range(len(value)):
        new_row=[]
        for j in range(len(numbers)):
            new_row.append(numbers[j]+value[i])
        new_lst.append(new_row)
            
    return new_lst


###Task 5

from string import punctuation

def lower_case_word_list(text):
    """ Converts text with into list of words without whitespace and punctuation.

    For example:
    >>> lower_case_word_list('He counted: "one, two, three." Then: Silence!')
    ['he', 'counted', 'one', 'two', 'three', 'then', 'silence']
    >>> lower_case_word_list('No way out---at least no obvious one.')
    ['no', 'way', 'out', 'at', 'least', 'no', 'obvious', 'one']
    """
    text_cleaned = text.lower()
    for p in punctuation:
        text_cleaned = text_cleaned.replace(p, ' ')
    word_list = text_cleaned.split()
    return word_list    

if __name__ == "__main__":
    import doctest
    doctest.testmod(verbose=True)
    
