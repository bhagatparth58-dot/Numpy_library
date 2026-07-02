import numpy as np

try:
    # Ask the user for the number of random values
    n = int(input("Enter how many random numbers you want to generate: "))

    # Check for valid input
    if n <= 0:
        raise ValueError("Number must be greater than 0.")

    # Generate random numbers between 10 and 100
    arr = np.random.randint(10, 101, size=n)

    # Print the generated array
    print("\nGenerated Array:")
    print(arr)

    # Statistics
    print("\nStatistics:")
    print("Mean:", np.mean(arr))
    print("Median:", np.median(arr))
    print("Standard Deviation:", np.std(arr))
    print("Minimum Value:", np.min(arr))
    print("Maximum Value:", np.max(arr))

    # Try to reshape into a 2D array
    print("\nReshaped 2D Array and Row-wise Sum:")

    rows = int(np.sqrt(n))

    # Find a suitable number of rows
    while rows > 1:
        if n % rows == 0:
            cols = n // rows
            matrix = arr.reshape(rows, cols)
            print(matrix)

            print("\nRow-wise Sum:")
            print(np.sum(matrix, axis=1))
            break
        rows -= 1
    else:
        print("Reshaping into a proper 2D matrix is not possible.")

except ValueError as e:
    print("Error:", e)

except Exception as e:
    print("Unexpected Error:", e)