import streamlit as st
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
    
    common = ["password", "123456", "qwerty", "admin"]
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
                    return f"⚠️ BREACHED {count} times!"
        return "✅ Not found in known breaches"
    except:
        return "⚠️ Could not check breach database"

def generate_strong_password(length=16):
    characters = string.ascii_letters + string.digits + "!@#$%^&*"
    return ''.join(random.choice(characters) for _ in range(length))

# ====================== WEB APP ======================
st.set_page_config(page_title="🔐 Password Strength Checker", page_icon="🔐")

st.title("🔐 Password Strength Checker")
st.markdown("**Cybersecurity Portfolio Project - Ubuntu VM**")

tab1, tab2 = st.tabs(["Check Password", "Generate Strong Password"])

with tab1:
    password = st.text_input("Enter a password to check", type="password")
    if st.button("Check Strength", type="primary"):
        if password:
            score, feedback = check_password_strength(password)
            result = check_breached(password)
            
            if score >= 5:
                st.success("✅ Excellent password!")
            elif score >= 3:
                st.warning("🟡 Moderate – can be better")
            else:
                st.error("❌ Weak password")
            
            st.progress(score / 6.0)
            st.write(f"**Score: {score}/6**")
            for msg in feedback:
                st.write(msg)
            st.write(result)
        else:
            st.warning("Please enter a password")

with tab2:
    length = st.slider("Password length", 12, 32, 16)
    if st.button("Generate Strong Password", type="primary"):
        pwd = generate_strong_password(length)
        st.code(pwd, language=None)
        st.success("✅ Strong password generated!")

st.caption("Made by Victor francis")
