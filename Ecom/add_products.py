import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Ecom.settings')
django.setup()

from ecomapp.models import Ecommerce

# Sample products with image URLs
products = [
    {
        'prod_name': 'Floral Shirt',
        'prod_desc': 'Beautiful floral print shirt',
        'prod_rate': 'Fashion',
        'price': '45',
        'image': 'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=400'
    },
    {
        'prod_name': 'Denim Shirt',
        'prod_desc': 'Classic denim casual shirt',
        'prod_rate': 'Casual',
        'price': '55',
        'image': 'https://images.unsplash.com/photo-1506629082632-937cc2de8552?w=400'
    },
    {
        'prod_name': 'Blue Shirt',
        'prod_desc': 'Cool blue casual shirt',
        'prod_rate': 'Casual',
        'price': '50',
        'image': 'https://images.unsplash.com/photo-1520006955696-0ad21ae52fe0?w=400'
    },
    {
        'prod_name': 'White Shirt',
        'prod_desc': 'Pure white formal shirt',
        'prod_rate': 'Formal',
        'price': '60',
        'image': 'https://images.unsplash.com/photo-1598032895917-f0938d6fb0e4?w=400'
    },
    {
        'prod_name': 'Cargo Shorts',
        'prod_desc': 'Comfortable cargo shorts',
        'prod_rate': 'Casual',
        'price': '40',
        'image': 'https://images.unsplash.com/photo-1591089681391-5f12f72f9b1f?w=400'
    },
    {
        'prod_name': 'Red Jacket',
        'prod_desc': 'Trendy red windbreaker',
        'prod_rate': 'Fashion',
        'price': '85',
        'image': 'https://images.unsplash.com/photo-1611083326966-a815a0b0c0c6?w=400'
    },
]

# Add products to database
for product in products:
    obj, created = Ecommerce.objects.get_or_create(
        prod_name=product['prod_name'],
        defaults={
            'prod_desc': product['prod_desc'],
            'prod_rate': product['prod_rate'],
            'price': product['price'],
            'image': product['image']
        }
    )
    if created:
        print(f"✓ Added: {product['prod_name']}")
    else:
        print(f"- Already exists: {product['prod_name']}")

print("\nProducts added successfully!")
