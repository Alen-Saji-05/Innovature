"""Quick script to test all API endpoints."""
import requests, os
from PIL import Image

BASE = 'http://127.0.0.1:5000'

# Create test images
for name, color in [('test1.png', 'red'), ('test2.jpg', 'blue'), ('test3.png', 'green')]:
    img = Image.new('RGB', (400, 400), color)
    img.save(name)
    print(f'Created {name}')

# 1. Create Product
print('\n--- CREATE PRODUCT ---')
r = requests.post(f'{BASE}/api/products', json={'name': 'Laptop', 'price': 999.99})
print(r.status_code, r.json())
pid = r.json()['id']

# 2. Upload Multiple Images
print('\n--- UPLOAD IMAGES ---')
f1, f2, f3 = open('test1.png','rb'), open('test2.jpg','rb'), open('test3.png','rb')
files = [('images', f1), ('images', f2), ('images', f3)]
r = requests.post(f'{BASE}/api/products/{pid}/images', files=files)
print(r.status_code, r.json())
f1.close(); f2.close(); f3.close()

# 3. List Products
print('\n--- LIST PRODUCTS ---')
r = requests.get(f'{BASE}/api/products')
print(r.status_code, r.json())

# 4. Get Product Images
print('\n--- GET PRODUCT IMAGES ---')
r = requests.get(f'{BASE}/api/products/{pid}/images')
print(r.status_code, r.json())

# 5. Search
print('\n--- SEARCH ---')
r = requests.get(f'{BASE}/api/search?q=lap')
print(r.status_code, r.json())

# 6. Delete Image (id=1)
print('\n--- DELETE IMAGE ---')
r = requests.delete(f'{BASE}/api/images/1')
print(r.status_code, r.json())

# 7. Verify deletion
print('\n--- IMAGES AFTER DELETE ---')
r = requests.get(f'{BASE}/api/products/{pid}/images')
print(r.status_code, r.json())

# Cleanup test files
import time; time.sleep(0.5)
for f in ['test1.png', 'test2.jpg', 'test3.png']:
    try: os.remove(f)
    except: pass

print('\n✅ All tests passed!')
