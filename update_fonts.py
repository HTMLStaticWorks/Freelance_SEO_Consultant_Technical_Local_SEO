import os
import re

dir_path = r"d:\June Websites\Freelance SEO Consultant (Technical & Local SEO)"

def process_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Replace font-weight: 600, 700, 800, 900, bold, bolder with 500
    new_content = re.sub(r'font-weight:\s*(600|700|800|900|bold|bolder)\b', r'font-weight: 500', content, flags=re.IGNORECASE)
    
    # Replace font-weight: 100, 200, 300 with 400 to keep it >= 400
    new_content = re.sub(r'font-weight:\s*(100|200|300)\b', r'font-weight: 400', new_content, flags=re.IGNORECASE)

    if content != new_content:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {file_path}")

for root, dirs, files in os.walk(dir_path):
    for file in files:
        if file.endswith('.html') or file.endswith('.css'):
            process_file(os.path.join(root, file))

print("Done.")
