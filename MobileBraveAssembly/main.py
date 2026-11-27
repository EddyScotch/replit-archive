def a(string, old, new):
  sub_string = ""
  for i in string:
    if i == old:
      i = new
    sub_string += i
  return sub_string