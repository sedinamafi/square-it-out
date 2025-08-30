
start_range = int(input("Enter the starting number of the range: "))
end_range = int(input("Enter the ending number of the range: "))

odd_squares = []
even_squares = []

for num in range(start_range, end_range + 1):
    square = num ** 2
    if num % 2 == 0:  
        even_squares.append(square)
    else:  
        odd_squares.append(square)

print(f"Odd squares in the range [{start_range}, {end_range}]: {odd_squares}")
print(f"Even squares in the range [{start_range}, {end_range}]: {even_squares}")