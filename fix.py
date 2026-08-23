import re
import os

for f in ['index.html', 'generate_charts.py']:
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    # Fix instances like r1":" -> r1:"
    new_content = re.sub(r'([rs][12])":"', r'\1:"', content)
    
    with open(f, 'w', encoding='utf-8') as file:
        file.write(new_content)
        
print("Replaced all syntax errors in JSON structure")
