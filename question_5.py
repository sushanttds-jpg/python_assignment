n = int(input("Enter a number (0 or more): "))
if n < 0:
    raise SystemExit("Please enter 0 or a positive number")
binary = "0" if n == 0 else ""
while n > 0:
    binary = str(n % 2) + binary  # remainders come out last digit first
    n = n // 2
print("In binary form:", binary)
