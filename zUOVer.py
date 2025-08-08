with open("client.exe", "rb") as f:
    data = f.read()

# Decode as ASCII, ignoring non-text bytes
text = data.decode(errors="ignore")

# Search for typical version patterns
import re
matches = re.findall(r"\d\.\d+\.\d+\w?", text)
for m in matches:
    print("Found version:", m)
