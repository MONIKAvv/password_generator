import random 
import string

def generate_password(length):
  uppercase_letters = string.ascii_uppercase
  lowercase_letters = string.ascii_lowercase
  digits = string.digits
  symbols = string.punctuation

  all_characters = uppercase_letters+lowercase_letters+digits+symbols

  password = [
    random.choice(uppercase_letters),
    random.choice(lowercase_letters),
    random.choice(digits),
    random.choice(symbols)
  ]

  for i in range(length - 4):
    password.append(random.choice(all_characters))

  random.shuffle(password)
  return ''.join(password)

def main():
  print("=" * 50)
  print("       SEURE PASSWORD GENERATOR")
  print("=" * 50)

  while True:
    try:
      length = int(input("\nEnter the desired password length (minimum 4):"))
      if length <4:
        print("Password length should be atleast 4 characters")
      else:
        break
    except ValueError:
      print("Please Enter a valid number.")

  generated_password = generate_password(length)

  print("\n" + "=" * 50)
  print("Your generated password is: ")
  print(f"\n{generated_password}\n")
  print("=" * 50)


if __name__ =="__main__":
  main()