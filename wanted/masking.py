number=int(input("enter your password : "))
original_len = len(str(number)) # দৈর্ঘ্য ৮

# শেষ ২টা ডিজিট নাও (32) এবং বাকিটা X দিয়ে ভরাট করো
masked = str(number)[-2:].rjust(original_len, "X")

print(masked) 
# আউটপুট: XXXXXX32