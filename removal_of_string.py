text = input("Enter any String : ")
remove = input("What do you want to remove from the Entered String: ")
result = text.replace(remove, "")  # works for one letter or a whole word
print(f"The removed string :{remove} after removal will be result :{result}")
