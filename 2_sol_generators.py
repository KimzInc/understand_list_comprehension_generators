# Generators 
"""
Generators are a type of iterable, like lists or tuples.
# They allow you to iterate through a sequence of values without storing them all in memory at once
# They are defined using a function with the 'yield' keyword
# They are more memory efficient than lists, especially for large datasets
# Similar to list comprehensions, but use parentheses instead of square brackets
"""
# (expression for item in iterable if condition) : Generator expression

# Create a generator for squares of numbers from 1 to 10
squares_gen = (x**2 for x in range(1, 11))
# Print the squares generated
print(squares_gen)
print(list(squares_gen))

print("------------------------------------------------")

# Generator function with yield
def even_squares_gen():
    for x in range(1, 11):
        square = x**2
        if square % 2 == 0:
            yield square

# Print the even squares generated
even_squares_gen_instance = even_squares_gen()
print(list(even_squares_gen_instance))

print("------------------------------------------------")
def count_up_to(n):
    count = 1
    while count <= n:
        yield count
        count += 1

# Create a generator for counting up to 10
count_gen = count_up_to(10)
print(next(count_gen))  # Get the first value
print(next(count_gen))  # Get the second value  
print(list(count_gen))  # Get the rest of the values\

print("------------------------------------------------")