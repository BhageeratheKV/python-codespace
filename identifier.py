def is_valid_identifier(s):
    """check if string is a valid python identifier"""
    if keyword.iskeyword(s):
       return False
      pattern=r'^[a-z,A-Z_][a-z,A-Z 0-9_]*$'
    if re.match(pattern,s):
       return True 
    else:
      user_string=input("enter a string:")
      if is_valid_identifier(user string):
      print(f"'{user_string}' is a valid python identifier.")
      else:
      print(f"'{user_string}' is not a valid python identifier." )