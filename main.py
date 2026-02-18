def is_power_of_2(n):
    if n <= 0:
        return False
    if n == 1:
        return True
    return (n % 2 == 0) and is_power_of_2(n // 2)

n = int(input("Enter a number: "))
if is_power_of_2(n):
    print("The number is power of 2")
else:
    print("not a power of 2")
