import requests
import csv
import time

API_KEY = "AIzaSyAR2drM3voJbeaUHYEf8KviqzqXN7YUeLg"
SEARCH_ENGINE_ID = "821689a7e5fbf417c"

def get_image_url(product_name):
    query = f"{product_name} product packaging"
    url = f"https://www.googleapis.com/customsearch/v1?q={query}&cx={SEARCH_ENGINE_ID}&searchType=image&key={API_KEY}&num=1"
    response = requests.get(url)
    data = response.json()
    try:
        return data['items'][0]['link']
    except:
        return "Not found"

# Read CSV and add image column
with open('HD2_LIST copy.csv', mode='r') as infile, open('HD2_LIST_with_images.csv', mode='w', newline='') as outfile:
    reader = csv.DictReader(infile)
    fieldnames = reader.fieldnames + ['Image_URL']
    writer = csv.DictWriter(outfile, fieldnames=fieldnames)
    writer.writeheader()

    for row in reader:
        name = row['Item_Name']
        print(f"Searching image for: {name}")
        row['Image_URL'] = get_image_url(name)
        writer.writerow(row)
        time.sleep(1)  # Be respectful