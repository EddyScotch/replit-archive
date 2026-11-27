# Exercise 1
def push_first_odd_back(lst):
  for i in lst:
    if i % 2 == 1:
      first_odd = i
      lst.pop(lst.index(i))
      lst.append(first_odd)
      break

# Exercise 2
def flatten(lst):
    flattened_list = []
    for i in lst:
      for j in i:
        flattened_list.append(j)
    return flattened_list

# Exercise 3.1
def squares_of_evens(lst):
    squares_lst = [x ** 2 for x in lst if x % 2 == 0]
    return squares_lst

# Exercise 3.2
def nth_power_of_evens(lst, n):
  nth_lst = [x ** n for x in lst if x % 2 == 0]
  return nth_lst

# Exercise 4
def substitute_base(string, old, new):
  sub_string = ""
  for i in string:
    if i == old:
      i = new
    sub_string += i
  return sub_string

# Exercise 5
def combine(lst):
  new_list = []
  if len(lst) == 1:
    return lst[0] 
  else:
    new_list = lst[0] + combine(lst[1:])
    return new_list

# Exercise 6
def base_freq(string):
  base = {}
  base["A"] = 0
  base["C"] = 0
  base["G"] = 0
  base["T"] = 0
  for item in string:
    if item == "A":
      base["A"] += 1
    elif item == "C":
      base["C"] += 1
    elif item == "G":
      base["G"] += 1
    else:
      base["T"] += 1
  return base

# Exercise 7.1
def substitute_chars(string, replacements):
  list_keys = list(replacements.keys())
  list_values = list(replacements.values())
  new_string = ""
  for item in string:
    if item in list_keys:
      item = list_values[list_keys.index(item)]
    new_string += item
  return new_string

# Exercise 7.2
def invert_dict(original):
  original_keys = list(original.keys())
  original_values = list(original.values())
  new = {}
  for i in range(len(original_values)):
    new[original_values[i]] = original_keys[i]
  return new
