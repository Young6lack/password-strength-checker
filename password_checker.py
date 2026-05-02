import re
import hashlib
import requests
import random
import string

def check_password_strength(password):
    score = 0
    feedback = []
    
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("❌ Too short – use at least 12 characters")
    
    if re.search(r'[A-Z]', password): score += 1
    else: feedback.append("❌ Add uppercase letter")
    
    if re.search(r'[a-z]', password): score += 1
    else: feedback.append("❌ Add lowercase letter")
    
    if re.search(r'\d', password): score += 1
    else: feedback.append("❌ Add a number")
    
    if re.search(r'[!@#$%^&*(),.?":{}|<>]', password): score += 1
    else: feedback.append("❌ Add special character")
    
    common = ["password", "123456", "qwerty", "admin", "letmein"]
    if any(word in password.lower() for word in common):
        score = 0
        feedback.append("❌ Very common weak password")
    
    return score, feedback

def check_breached(password):
    try:
        sha1 = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
        prefix, suffix = sha1[:5], sha1[5:]
        response = requests.get(f"https://api.pwnedpasswords.com/range/{prefix}")
        if response.status_code == 200:
            for line in response.text.splitlines():
                h, count = line.split(':')
                if h == suffix:
                    return f"⚠️ BREACHED {count} times! Never use this."
        return "✅ Not found in known breaches"
    except:
        return "⚠️ Could not check (check your internet)"

def generate_strong_password(length=16):
    characters = string.ascii_letters + string.digits + "!@#$%^&*"
    return ''.join(random.choice(characters) for _ in range(length))

# CLI Mode
if __name__ == "__main__":
    print("🔐 Password Strength Checker\n")
    choice = input("1. Check password\n2. Generate strong password\nChoose (1/2): ")
    
    if choice == "1":
        pwd = input("Enter password: ")
        score, feedback = check_password_strength(pwd)
        print("\n=== REPORT ===")
        print(f"Score: {score}/6")
        for msg in feedback: print(msg)
        print(check_breached(pwd))
    else:
        print("Generated:", generate_strong_password())