emails=list(input("enter the emails of your and also your friends : ").split())
new=[i.lower() if i.endswith(".con") else i.replace(".con",".com") for i in emails]
print(f"the new list of the corrected emails is {new}")