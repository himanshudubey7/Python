import re
n = "himanshuman"
pattern = re.compile(r'man')
matches = pattern.finditer(n)
for match in matches:
    print(match)