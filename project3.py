import random
import string
password = ""
arr = []
passwordstring = string.ascii_letters+string.punctuation+string.digits
for i in range(8):
    arr.append(random.choice(passwordstring))
password = ''.join(arr)
print(password)