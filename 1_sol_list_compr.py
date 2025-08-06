# print(__file__)
# Create a list of squares of numbers from 1 to 10

# squares = []
# for x in range(1, 11):
#     squares.append(x**2)
# print(squares)

print("--------------------------------------------")

squares = [x**2 for x in range(1, 11)]  
#Print the list of squares
print(squares)

# add a conditional to filter even squares
even_squares = [x for x in squares if x % 2 == 0]   
# Print the list of even squares
print(even_squares)

# Create a list of labels for numbers 1 to 10: if even label as "even", else "odd"
labels = ["even" if x % 2 == 0 else "odd" for x in range(1, 11)]
# Print the labels for numbers 1 to 10
print(labels)


colors = ["red", "green"]
sizes = ['S', 'M', 'L']
combinations = [(color, size) for color in colors for size in sizes]
print(combinations)
# Create a list of tuples with color and its length

print("-------------------------------------------")
divisible = [x for x in range(1, 21) if x % 2 == 0 if x % 3 == 0]
print(divisible)