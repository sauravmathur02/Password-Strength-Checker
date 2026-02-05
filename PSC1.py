import re  # Import regular expressions module for pattern matching

def check_pass_strength(password):
    if len(password) < 8:
        return "Weak: Password must be at least 8 characters long."
    if not any(char.isdigit() for char in password):
        return "Weak: Password must contain at least one digit."
    if not any(char.isupper() for char in password):
        return "Weak: Password must contain at least one uppercase letter."
    if not any(char.islower() for char in password):
        return "Weak: Password must contain at least one lowercase letter."
    if not re.search(r'[!@#$%^&*()\-_+=\[\]{};:,.<>?/\\|`~]', password):
        return "Medium: Password should contain at least one special character."
    
    return "Strong: Your password is secure."

def pass_checker():
    print("Welcome to the Password Strength Checker.\n")

    while True:
        try:
            password = input("Enter your password (or type 'exit' to quit): ").strip()
            
            if password.lower() == 'exit':
                print("Thank you for using the Password Strength Checker. ")
                break

            result = check_pass_strength(password)
            print(result)

        except KeyboardInterrupt:
            print("\n\nProcess interrupted by user. Goodbye!")
            break

        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            continue

# Entry point
if __name__ == "__main__":
    pass_checker()
