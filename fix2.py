import re

with open('generate_charts.py', 'r', encoding='utf-8') as f:
    content = f.read()

# It became {"r1:"55"
# We want {"r1":"55"
new_content = re.sub(r'([rs][12]):"', r'\1":"', content)

with open('generate_charts.py', 'w', encoding='utf-8') as f:
    f.write(new_content)
    
print("Fixed Python dictionary syntax in generate_charts.py")
