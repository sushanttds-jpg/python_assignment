# Python Lab Assignment (BDS, Semester 2)

[![CI](https://github.com/sushanttds-jpg/python_assignment/actions/workflows/ci.yml/badge.svg)](https://github.com/sushanttds-jpg/python_assignment/actions)

My solutions to 31 Python lab questions for the Bachelor of Data Science at Tribhuvan University. Python 3.10 or newer, no other packages.

```bash
python question_23.py                # run any question on its own
python -m unittest discover tests    # tests for Q23, Q26, Q30 and removal_of_string
```

- `question_N.py` answers question N below. Question 21 is in `bds-semester2-practicals/`, next to the output screenshots.
- Question 30 has two versions: a plain loop in `bds-semester2-practicals/`, and `question_30.py` with for-else and while-else.
- `removal_of_string.py` is an extra: it removes a chosen letter or word from a string.

## Questions

1. Write a python script and do the following commands in order to perform the following
commands in bash console:
pwd, ls, cd, touch, python, mkdir, rm, etc.
2. Write a python program to find the gpa according to the criteria implemented in Data Science
(BDS) using logical and operators.
3. Program to differentiate an identity and membership operators.
4. Program to convert a temperature given in Fahrenheit into Celsius.
5. Program to convert the decimal number into binary form.
6. Program to convert the seconds into hour, minutes and seconds.
7. Program to find area and circumference of circle using math module.
8. Program to find the entered number is palindrome or not.
9. Program to convert the string values into integer values using the built-in functions str() and
int().
10. Program to find the even numbers from 1 to 100 using list sequence.
11. Program to implement bytes and bytearrays.
12. Program to implement tuple and list.
13. Program to implement nested dictionaries.
14. Program to implement type() and isinstance().
15. Program to implement any six string methods.
16. Program to implement any ten methods in set.
17. Program to print the id, name, salary of n employees with average salary using nested
dictionaries.
18. Using nested dictionary write a program to calculate the percentage of n students having roll,
name, fee, marks(5 subjects). And calculate the average percentage of the students. Display the
data in descending order.
19. Program to implement the collection module(namedtuple, defaultdict, dequeue chainmap,
counter.
20. Program to demonstrate the importance of small value caching.
21. Program to show the difference between positive and negative indexing with slicing.
22. Program to calculate discount using conditional statements

a) If purchased amount is greater than or equal to 5000, discount is 10%
b) If purchased amount is greater than or equal to 4000 and less than 5000, discount is 7%
c) If purchased amount is greater than or equal to 3000 and less than 4000, discount is 5%
d) If purchased amount is greater than or equal to 2000 and less than 3000, discount is 3%
e) If purchased amount is less than 2000, discount is 2%
23. WAP to find the Body Mass Index of a person using the following formula and conditions.
BMI=Weight/Height*Height
BMI <18.0 then Underweight
BMI >=18.0 and BMI<24.9 then Normal
BMI >=25 and BMI<30 then Over Weight
BMI>=30 then Obese
24. Program to find the largest number among 3 numbers using nested if-else statements.
25. Rates of tax on gross salary(yearly) are as shown below:
Income Tax
Up to Rs. 5,00,000 1%
Rs. 5,00,001 – 7,00,000 10%
Rs. 7,00,001 – 10,00,000 20%
Rs. 10,00,001 – 20,00,000 30%
Rs. 20,00,001 – 50,00,000 36%
Above Rs. 50,00,000 39%
Calculate the exact monthly salary of an individual employee who gets the monthly gross salary
of 125000.
26. Program to convert the date of birth from B.S. to A.D. using proper conditions and criteria.
27. Program to find the real and imaginary roots of a quadratic equation using discriminant.
28. Write a program using match statement to develop a simple calculator for +, -, *, /, and %
operators.
29. Program to implement the use of break and continue in real world programs.
30. Program to calculate and print the summation of
    S = 1 + x - 2x^2 + 3x^3 - 4x^4 + 5x^5 ... n x^n
    using for-else and while-else loops.
31. Program to implement the walrus operator.(Write a meaningful program to solve real problems)
