# Name:
# DS5010

# In-class exercise
# For these exercises: Do NOT use an in-built function 
# or something that would otherwise trivialize this process.

def mean(values):
    """
    Create a function that will take in a list of integers or floats and return the average
    

    param: values - a list-like structure of numbers (ints or floats)
    returns: average of all numbers in values

    Ex. [1,2,3] --> 2
    """
    return sum(values) / len(values)

def mode(items):
    """
    2. Create a function that will take a list of values and return the item that occurs most 
    frequently within that list

    param: items - a list-like structure of any data type
    returns: the value wihin items that occurs most frequently
    Ex. ['c','d',2, False, 2,'d', 'd', 'd', 2 ] --> 'd'
    """
    counts = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1
    return max(counts, key=counts.get)

def which(x, value):
    """
    Searhcers for all occurances of a value in in a list-like structure
    param: x - a list-like structure to search for occurances of value
    param: value - a value to find in x
    returns: a tuple containing all indicies of value within the list.  
    Tuple should be empty if x does not contain value

    Ex: which([1, 2, 2, 1, 2], 2) --> (1, 2, 4)
    """
    indicies = []
    for idx, val in enumerate(x):
        if val == value:
            indicies.append(idx)
    return tuple(indicies)

def test_mean():
    assert mean([1, 2, 3]) == 2
    assert mean([1, 2, 3, 4]) == 2.5

def test_mode():
    assert mode([1, 2, 2, 1, 2]) == 2

def test_which():
    assert which([1, 2, 2, 1, 2], 2) == (1, 2, 4)
    assert which([1, 2, 2, 1, 2], 1) == (0, 3)
    assert which([1, 2, 2, 1, 2], 3) == ()


test_mean()
test_mode()
test_which()