# Python keeps one shared object for small integers (-5 to 256), so equal small
# values are the same object. Larger integers are separate objects.
# int("...") builds the numbers at run time; typing 257 twice in one script
# would let the compiler share a single object and hide the difference.
a = int("5")
b = int("5")
print(id(a) == id(b))  # True: small integer, shared

x = int("257")
y = int("257")
print(id(x) == id(y))  # False: two separate objects
