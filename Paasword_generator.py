import string
 # has predefined list like string.ascii(Contains all alphabets:upper and lowercase),string.digits(has all 0-9 digits),
 # string.punctuation(has all punctuation marks import secrets 
import secrets
 # Step 1: Take input from the user to ask the length of the password
length = int(input("Enter desired password length: (minimum of length 8)" " ")) 
#Ensuring that the minimum length of password is 8
if length <8: raise ValueError("The minimum length of the password must be 8:") 

#Characters or symbols which should be present atleast once for better security
lower=secrets.choice(string.ascii_lowercase)
upper=secrets.choice(string.ascii_uppercase) 
digits=secrets.choice(string.digits) 
symbols=secrets.choice(string.punctuation)

# Step 2: Create character pool 
characters = string.ascii_letters + string.digits + string.punctuation 
'''This character pool has all the alphabets(uppercase and lowercase) because of list string.ascii.
 It also has the all the digits(0-9) because of string.digits list 
 and also has all punctuation marks because of string.punctuation list 
 from this character pool only we will be generating the password of various combinations''' 
 
 #remaininng characters to reach desired length entered by the user: 
remaining =''.join(secrets.choice(characters) for i in range(length-4)) 
#Combine this all and shuffle : 
password_list = list(lower + upper + digits + symbols + remaining) 
secrets.SystemRandom().shuffle(password_list)

# Step 3: join to make final password 
password=''.join(password_list) 

# Step 4: Print it 
print("Your random password is:", password)
