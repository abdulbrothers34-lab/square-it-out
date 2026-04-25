def find_square(a, b):
    square = []
    even_square = []
    odd_square = []

    for num in range(a, b + 1):
        s = num ** 2
        square.append(s)

    for x in square:
        if x % 2 == 0:
            even_square.append(x)
        else:
            odd_square.append(x)

    print("Squares:", square)
    print("Even squares:", even_square)
    print("Odd squares:", odd_square)


start = int(input("Enter start number: "))
stop = int(input("Enter end number: "))

find_square(start, stop)