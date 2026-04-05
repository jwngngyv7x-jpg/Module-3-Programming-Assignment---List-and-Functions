Python 3.14.3 (v3.14.3:323c59a5e34, Feb  3 2026, 11:41:37) [Clang 16.0.0 (clang-1600.0.26.6)] on darwin
Enter "help" below or click "Help" above for more information.
>>> things = ["mozzarella", "cinderella", "salmonella"]
... 
>>> # The person is "cinderella" at index 1
... things[1] = things[1].capitalize()
>>> print(things)
['mozzarella', 'Cinderella', 'salmonella']
>>> # Did it change the element in the list?
... # Yes, but only because we explicitly assigned the capitalized version back to things[1].
... # Just calling .capitalize() without assignment would not update the list.
>>> # The cheesy element is "mozzarella" at index 0
... things[0] = things[0].upper()
>>> print(things)
['MOZZARELLA', 'Cinderella', 'salmonella']
>>> # The disease is "salmonella" at index 2
... del things[2]
>>> print(things)
['MOZZARELLA', 'Cinderella']
