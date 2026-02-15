def solve_problem_1(num):
    """
    Project Euler Problem 1:
    Return the sum of all natural numbers less than `num` that are divisible by 3 or 5.

    Example: num=10 -> multiples are 3, 5, 6, 9 -> sum = 23
    """

    total = 0  # Accumulator to keep track of the running sum of valid multiples

    # Loop through every integer from 0 up to (but not including) num
    for i in range(num):
        # Check if i is a multiple of 3 OR a multiple of 5
        # Using OR avoids double-counting numbers like 15 because we only add i once.
        if i % 3 == 0 or i % 5 == 0:
            total += i  # Add this multiple to the running total

    return total  # Final sum of all multiples of 3 or 5 below num


if __name__ == '__main__':
    # Compute the answer for the classic Euler input: all numbers below 1000
    result = solve_problem_1(1000)

    # Print the result to the console
    print(result)
