def find_and_replace(s,old,substring,new_substring):
    """find and replace a substring in a string"""
    return s.replace(old_substring,new_substring)
user_string=input("enter a string:")
old_substring=input("enter the substring to replace:")
new_substring=input("enter the new substring:")
replaced_string=find_and_replace 
print(f"string after replacement:{replaced_string}")
