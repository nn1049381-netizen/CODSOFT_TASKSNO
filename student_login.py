import hashlib
import hmac
import getpass

username = "student"

salt = b"student-login-demo-salt"
stored_hash = "f01a183387f9b42bbebfbd063a6fdc928b5927c2d570702c6690166823450fc4"

print("===== SECURE STUDENT LOGIN =====")

for attempt in range(3):

    user = input("Enter Username: ")
    password = getpass.getpass("Enter Password: ")

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        200000
    ).hex()

    if user == username and hmac.compare_digest(password_hash, stored_hash):
        print("Login Successful!")
        print("Welcome Student!")
        break
    else:
        print("Invalid Username or Password!")

else:
    print("Maximum login attempts reached!")
