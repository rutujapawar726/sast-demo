import os

# Insecure use of eval (potential code injection)
user_input = input("Enter an expression: ")
result = eval(user_input)

# Hardcoded secret (security risk)
api_key = "sk-1234567890abcdef"

# Insecure use of os.system (potential command injection)
filename = input("Enter filename: ")
os.system("cat " + filename)
