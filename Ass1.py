from typing import List, Dict

# BUG 1: Using undefined variable
def get_undefined_var():
    return x  # x is not defined

# BUG 2: Division by zero
def divide_by_zero():
    a = 10
    return a / 0  # Division by zero

# BUG 3: Index out of range
def get_item_from_list():
    lst = [1, 2, 3]
    return lst[5]  # IndexError

# BUG 4: Function with unreachable code (Python static analyzers detect as bug)
def unreachable_code():
    return 1
    x = 10  # unreachable

# BUG 5: Wrong function call (TypeError)
def wrong_function_call():
    s = "hello"
    return s(5)  # TypeError: 'str' object not callable

# BUG 6: Attribute error
def attribute_error_bug():
    a = 5
    return a.append(10)  # int has no attribute 'append'

# BUG 7: KeyError
def key_error_bug():
    d = {"a": 1}
    return d["b"]  # KeyError

# BUG 8: Unpacking error
def unpacking_error_bug():
    a, b = [1]  # ValueError: not enough values to unpack

# Test calls
try:
    get_undefined_var()
except NameError:
    pass

try:
    divide_by_zero()
except ZeroDivisionError:
    pass

try:
    get_item_from_list()
except IndexError:
    pass

try:
    unreachable_code()
except Exception:
    pass

try:
    wrong_function_call()
except TypeError:
    pass

try:
    attribute_error_bug()
except AttributeError:
    pass

try:
    key_error_bug()
except KeyError:
    pass

try:
    unpacking_error_bug()
except ValueError:
    pass
