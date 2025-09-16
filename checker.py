import base64

with open("MSXLV_CHECKER.py", "rb") as f:
    encrypted = f.read()

code = base64.b64decode(encrypted)
exec(code)
