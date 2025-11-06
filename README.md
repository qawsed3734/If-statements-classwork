# a code that will identify age ranges(adult, child, teenager and senior) 
age = int(input("Enter your age: "))

if 0 <= age <= 12:
    print("child")
elif 13 <= age <= 17:
    print("teenager")
elif 18 <= age <= 64:
    print("Adult.")
else:
    print("Senior.")
# a code that can identify time of the day using 24 hour format
time = int(input("Enter time in 24-hour format: "))
if 5 <= time < 12:
    print("Morning")
elif 12 <= time < 17:
    print("Afternoon")
elif 17 <= time < 20:
    print("Evening")
else:
    print("Night")
# a code that identify if nubers are devisible by 5 or not
def is_divisible_by_5(n):
  if n % 5 == 0:
    print(f"{n} is divisible by 5")
  else:
    print(f"{n} is not divisible by 5")

# Example usage:
def is_divisible_by_5(n):
  if n % 5 == 0:
    print(f"{n} is divisible by 5")
  else:
    print(f"{n} is not divisible by 5")
