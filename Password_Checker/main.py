import re

def check_password_strength(password):
    if(len(password)<8):
        return "Weak Password It must be include more than 8 words"
    if not any(char.isdigit() for char in password):
        return "Weak Password It must include digits"
    if not any(char.isupper() for char in password):
        return "Weak Password It must include Upper Case"
    if not any(char.islower() for char in password):
        return "Weak Password It must include Lower Case"
    if not re.search(r"[!@#$%^&*()\-_=+\[\]{};:'\",<>./?\\|`~]", password):
        return "Weak Password It must include speacial Character"
    return "Your Password is Secure Now"
    
 
def password_checker():
    print("Welcome to Password Checker")
    
    while True:
        password = input("Enter your Password (or type exit for quit) : ") 
        
        if password.lower() == "exit" and "quit":
            print("Thank you for using our tool")
            break
        result = check_password_strength(password)
        print(result)
        
if __name__ == "__main__":
    password_checker()        