# # -----------------------------
# # Question 1
# # -----------------------------
# # Convert temperature from Celsius to Fahrenheit and Kelvin

# celsius = float(input("enter temperature in Celsius: "))
# fahrenheit = (celsius * 9 / 5) + 32
# kelvin = celsius + 273.15

# print(f"Temperature in Fahrenheit: {fahrenheit:.2f}°F")
# print(f"Temperature in Kelvin: {kelvin:.2f}K")


# # -----------------------------
# # Question 2
# # -----------------------------
# # Determine whether a number is positive, negative, or zero and whether it is even or odd.

# number = int(input("enter a num: "))

# if number > 0:
#     num = "positive"
# elif number < 0:
#     num = "negative"
# else:
#     num = "zero"

# if number != 0:
#     if number % 2 == 0:
#         numis = "even"
#     else:
#         numis = "odd"
# else:
#     numis = "neither even nor odd"

# print(f"The number {number} is {num} and {numis}.")


# # -----------------------------
# # Question 3
# # -----------------------------
# # Calculate the sum of numbers from 1 to 100 that are multiples of 3 or 5, but skip those that are multiples of 15. Stop if the total sum exceeds 2000.

# total_sum = 0

# for i in range(1, 101):
#     if i % 15 == 0:
#         continue
#     if i % 3 == 0 or i % 5 == 0:
#         total_sum += i 

#     if total_sum > 2000:
#         print("Sum exceeded 2000, stopping the loop early.")
#         break

# print(f"The final total sum is: {total_sum:.2f}")

# def hour_to_minute(hour):
#     return hour*60

# h = float(input("Enter hour: "))
# print("Minute:", hour_to_minute(h))



# # -----------------------------
# # Question 1
# # -----------------------------

def process_numbers(numbers):
    unique_values = []
    for n in numbers:
        if n not in unique_values:
            unique_values.append(n)

    result = {
        "original_list": numbers,
        "unique_values": unique_values,
        "unique_count": len(unique_values)
    }
    return result

raw = input("Enter numbers separated by spaces: ")
num_list = [int(x) for x in raw.split()]
info = process_numbers(num_list)

print("\nTask 1 Result:")
print("Original list:", info["original_list"])
print("Unique values:", info["unique_values"])
print("Count of unique values:", info["unique_count"])

# # -----------------------------
# # Question 2
# # -----------------------------

def set_operations(set_a=None, set_b=None):
    if set_a is None:
        set_a = set()
    if set_b is None:
        set_b = set()

    union_set = set_a | set_b
    intersection_set = set_a & set_b
    difference_set = set_a - set_b

    return union_set, intersection_set, difference_set


print("\nTask 2 Result:")
s1 = {1, 2, 3, 4}
s2 = {3, 4, 5}

union_res, inter_res, diff_res = set_operations(set_a=s1, set_b=s2)
print("Set A:", s1)
print("Set B:", s2)
print("Union:", union_res)
print("Intersection:", inter_res)
print("Difference (A - B):", diff_res)


union_res2, inter_res2, diff_res2 = set_operations(set_a=s1)
print("\nWhen only Set A is provided:")
print("Set A:", s1)
print("Set B (default empty): set()")
print("Union:", union_res2)
print("Intersection:", inter_res2)
print("Difference (A - B):", diff_res2)


# # -----------------------------
# # Question 3
# # -----------------------------

mixed_tuple = (10, "hello", 3.14, True)
a, b, c, d = mixed_tuple

other_tuple = (10, "hello", 2.71, False)

print("\nTask 3 Result:")
print("mixed_tuple:", mixed_tuple)
print("Unpacked values:", a, b, c, d)
print("other_tuple:", other_tuple)

print("Are the tuples equal?", mixed_tuple == other_tuple)
print("Is mixed_tuple greater than other_tuple?", mixed_tuple > other_tuple)

# Main difference between lists and tuples:
# 1) Lists are mutable, I can change, add, or remove elements.
# 2) Tuples are immutable, once created, their elements cannot be changed.
# 3) Lists use square brackets [ ], tuples use parentheses ( ).
