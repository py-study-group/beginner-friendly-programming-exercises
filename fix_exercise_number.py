'''
ex.1:
Create two variables a and b, and initially set them each to a different number. Write a program that swaps both values.
'''

import numpy as np

a = input('Please enter number a: ')

b = input('Please enter number b: ')

a, b = int(a), int(b)

an_array = np.array([a, b])

a, b = int(an_array[1]), int(an_array[0])


print(f'''
a: {a}

b: {b}
''')