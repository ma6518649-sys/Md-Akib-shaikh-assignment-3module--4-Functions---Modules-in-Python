
#def factorial(number):
#    result = 1
#
#    for i in range(1, number + 1):
#        result *= i
#
#    return result
#
#
#answer = factorial(5)
#print("Factorial of 5 is:", answer)


def factorial_recursion(n):
    if n <= 1:
        return 1
    return n * factorial_recursion(n - 1)


number = int(input("Number daalo: "))

# Loop se factorial
loop_result = 1
for i in range(1, number + 1):
    loop_result *= i

# Recursion se factorial
recursion_result = factorial_recursion(number)
print("Loop se factorial:", loop_result)
print("Recursion se factorial:", recursion_result)
