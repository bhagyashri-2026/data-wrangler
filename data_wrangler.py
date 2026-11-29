# Data Wrangler Analytics Tool

# 1. Raw messy user data
raw_data = """
 Alice , ALICE@EMAIL.COM , 24
 bob@email.com , Bob , 30
 CHARLIE, charlie@email.com, 24
 David, david@blocked.com, 28
 Eve, eve@email.com, 22
"""

print("1. STRING CLEANING")
records = []

for line in raw_data.strip().split("\n"):
    parts = line.split(",")
    if len(parts) == 3:
        name = parts[0].strip().title()
        email = parts[1].strip().lower()
        age = parts[2].strip()

        if name and email and age.isdigit() and "@" in email:
            records.append([name, email, int(age)])

print("Cleaned records:")
for user in records:
    print(user)

# 2. Lists and list comprehension
print("\n2. LIST PROCESSING")
names = [user[0] for user in records]
names.append("Frank")
names.sort()

valid_email_names = [user[0] for user in records if "@" in user[1] and "." in user[1]]

print("All names:", names)
print("Names with valid email:", valid_email_names)

# 3. Tuples and tuple unpacking
print("\n3. TUPLE CONFIGURATION")
CONFIG = (100, "Guest", "v1.2")
max_users, default_role, version = CONFIG

print("Maximum users:", max_users)
print("Default role:", default_role)
print("Version:", version)
print("Guest appears:", CONFIG.count("Guest"), "time(s)")

# 4. Sets and set operations
print("\n4. SET PROCESSING")
domains = {user[1].split("@")[1] for user in records}
banned_domains = {"blocked.com"}
allowed_domains = domains.difference(banned_domains)
banned_users = [user[0] for user in records if user[1].split("@")[1] in banned_domains]

print("Unique email domains:", domains)
print("Banned domains:", banned_domains)
print("Allowed domains:", allowed_domains)
print("Users with banned domains:", banned_users)

# 5. Dictionaries and dictionary comprehension
print("\n5. DICTIONARY REPORT")
age_data = {user[0]: user[2] for user in records}
over_25 = {name: age > 25 for name, age in age_data.items()}

print("Name and age:", age_data)
print("Over 25?")

for name, status in over_25.items():
    print(name, ":", status)

print("\nData analysis completed.")
