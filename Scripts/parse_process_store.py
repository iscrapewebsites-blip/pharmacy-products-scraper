from lxml import html
from pathlib import Path

def parse_html_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        content = file.read()
    
    tree = html.fromstring(content)
    
    try:
        title = tree.xpath('//div[@class="O"]/div/h2[1]/text()')[0].strip()
    except IndexError:
        title = 'N/A'
    
    try:
        amount = tree.xpath('//div[@class="O"]/div/h2[2]/text()')[0].strip()
    except IndexError:
        amount = 'N/A'
    
    try:
        price = tree.xpath('//div/p[contains(text(), "₹")]/text()')[0].strip()
    except IndexError:
        price = 'N/A'
    
    return {
        'title': title,
        'amount': amount,
        'price': price
    }

grand_data = []
for file_path in Path('data').glob('item*.html'):
    data = parse_html_file(file_path)
    grand_data.append(data)

import csv
with open('output.csv', 'w', newline='', encoding='utf-8') as csvfile:
    fieldnames = ['title', 'amount', 'price']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    
    writer.writeheader()
    for data in grand_data:
        writer.writerow(data)
