Python 3.14.3 (v3.14.3:323c59a5e34, Feb  3 2026, 11:41:37) [Clang 16.0.0 (clang-1600.0.26.6)] on darwin
Enter "help" below or click "Help" above for more information.
>>> def good():
...     return ['Harry', 'Ron', 'Hermione']
... 
>>> # Test it
... print(good())
['Harry', 'Ron', 'Hermione']
>>> def get_odds():
...     for number in range(10):
...         if number % 2 != 0:
...             yield number
... 
>>> # Find and print the third value
... count = 1
>>> for odd in get_odds():
...     if count == 3:
...         print(f"The third odd number is: {odd}")
...         break
...     count += 1
... 
The third odd number is: 5
