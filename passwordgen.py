import random
import string
import tkinter as tk

def generate_password(length):
    if length < 4:
        print("Choose a length of at least 4 for a strong password.")
        return None

    all_chars = string.ascii_letters + string.digits + string.punctuation
    password = [
        random.choice(string.ascii_lowercase),
        random.choice(string.ascii_uppercase),
        random.choice(string.digits),
        random.choice(string.punctuation)
    ]
    password += random.choices(all_chars, k=length - 4)
    random.shuffle(password)
    return ''.join(password)

def copy_to_clipboard(text):
    r = tk.Tk()
    r.withdraw() 
    r.clipboard_clear()
    r.clipboard_append(text)
    r.update()  
    r.destroy()

def main():
    print("=== Password Generator ===")
    try:
        length = int(input("Enter desired password length: "))
    except ValueError:
        print("Invalid input! Please enter a number.")
        return

    password = generate_password(length)
    if password:
        print(f"Generated password: {password}")
        choice = input("Copy password to clipboard? (y/n): ").strip().lower()
        if choice == "y":
            copy_to_clipboard(password)
            print("Password copied to clipboard!")

if __name__ == "__main__":
    main()