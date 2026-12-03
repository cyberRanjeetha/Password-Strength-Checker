import getpass
password = getpass.getpass("Enter your password: ")

if len(password) >= 8:
    print("Password length is valid")
else:
    print("Password is too short")

has_upper = False
has_lower = False
for x in password:
   if x.isupper():
     has_upper = True
   if x.islower():
     has_lower = True

print("Has uppercase:",has_upper)
print("Has lowercase:", has_lower)

has_digit = False
for x in password:
    if x.isdigit():
        has_digit = True
        
print("Has digit:", has_digit)      


has_special = False
for x in password:
   if not x.isalnum():
      has_special = True
print("Has special character:", has_special)


score = 0
if len(password) >= 8:
   score += 1

if has_upper:
    score += 1

if has_lower:
    score += 1

if has_digit:
    score += 1

if has_special:
    score += 1
print("Final score:", score)


if score <= 2:
   print("weak password")
elif score <= 4:
   print("Medium password")
else:
      print("strong password")

