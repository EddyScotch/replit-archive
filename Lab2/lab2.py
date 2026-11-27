# Exercise 1
def push_first_odd_back(lst):
  for i in len(lst):
    if lst[i] % 2 == 1:
      first_odd = lst[i]
      lst.pop(i)
      lst.append(first_odd)
  pass

# Exercise 2
def flatten(lst):
    return lst

# Exercise 3.1
def squares_of_evens(lst):
    return lst

# Exercise 3.2
def nth_power_of_evens(lst, n):
    return lst

# Exercise 4
def substitute_base(string, old, new):
    return string

# Exercise 5
def combine(lst):
    return ""

# Exercise 6
def base_freq(string):
    return {}

# Exercise 7.1
def substitute_chars(string, replacements):
    return string

# Exercise 7.2
def invert_dict(original):
    return original
