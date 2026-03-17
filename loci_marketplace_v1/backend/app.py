from flask import Flask, render_template, request, redirect, url_for, flash
import os

app = Flask(__name__)
app.secret_key = "loci_secret_key_123"  # Required for flash messages

# Configure upload folder
UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Create uploads folder if it doesn't exist
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# Sample Product Data to match Loci images
products = [
    {"id": 1, "name": "Fresh Groceries Pack", "price": "120.00", "discount": "50%", "image": "https://via.placeholder.com/300"},
    {"id": 2, "name": "Modern Living Chair", "price": "450.00", "discount": "45%", "image": "https://via.placeholder.com/300"},
    {"id": 3, "name": "Winter Parka Jacket", "price": "89.00", "discount": "30%", "image": "https://via.placeholder.com/300"},
    {"id": 4, "name": "Sport Running Shoes", "price": "65.00", "discount": "40%", "image": "https://via.placeholder.com/300"},
]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/products')
def product_display():
    return render_template('products.html', products=products)

@app.route('/signup')
def signup():
    return render_template('signup.html')

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/create-store', methods=['GET', 'POST'])
def create_store():
    if request.method == 'POST':
        # Capture form data
        store_name = request.form.get('store_name')
        business_email = request.form.get('business_email')
        category = request.form.get('category')
        description = request.form.get('description')
        store_url = request.form.get('store_url')
        bank_account_number = request.form.get('bank_account_number')
        routing_number = request.form.get('routing_number')

        # Print data to terminal
        print("\n" + "="*50)
        print("STORE CREATION FORM DATA RECEIVED")
        print("="*50)
        print(f"Store Name: {store_name}")
        print(f"Business Email: {business_email}")
        print(f"Category: {category}")
        print(f"Description: {description}")
        print(f"Store URL: {store_url}")
        print(f"Bank Account Number: {bank_account_number}")
        print(f"Routing Number: {routing_number}")
        print("="*50 + "\n")

        # Redirect to dashboard after successful submission
        return redirect(url_for('dashboard'))

    return render_template('create_store.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/store-profile')
def store_profile():
    return render_template('store_profile.html')

@app.route('/seller/products')
def seller_products():
    return render_template('my_products.html')

@app.route('/seller/orders')
def seller_orders():
    return render_template('orders.html')

@app.route('/seller/finances')
def seller_finances():
    return render_template('finances.html')

@app.route('/manage-products')
def manage_products():
    return render_template('manage_products.html')

@app.route('/save-product', methods=['POST'])
def save_product():
    # Capture product data
    name = request.form.get('p_name')
    price = request.form.get('p_price')
    category = request.form.get('p_category')
    stock = request.form.get('p_stock')
    description = request.form.get('p_description')

    # Handle product image upload
    image = request.files.get('p_image')
    image_filename = 'No image uploaded'

    if image and image.filename:
        image_filename = image.filename
        image_path = os.path.join(app.config['UPLOAD_FOLDER'], image_filename)
        image.save(image_path)
        print(f"✓ Product Image saved to: {image_path}")

    # Print product details to terminal
    print("\n" + "="*60)
    print("NEW PRODUCT LISTED")
    print("="*60)
    print(f"Product Name: {name}")
    print(f"Category: {category}")
    print(f"Price: ${price}")
    print(f"Stock: {stock} units")
    print(f"Description: {description}")
    print(f"Image: {image_filename}")
    print("="*60 + "\n")

    # Flash success message
    flash(f"Successfully added {name} to your store!", "success")

    return redirect(url_for('manage_products'))

@app.route('/save-store-profile', methods=['POST'])
def save_store_profile():
    # Capture Personal Information fields
    first_name = request.form.get('first_name')
    last_name = request.form.get('last_name')
    email = request.form.get('email')
    phone_no = request.form.get('phone_no')

    # Capture Store Profile data
    store_name = request.form.get('store_name')
    store_description = request.form.get('store_description')
    business_email = request.form.get('business_email')
    phone_number = request.form.get('phone_number')

    # Capture Store Identity
    store_permalink = request.form.get('store_permalink')

    # Capture Store Locator
    street_address = request.form.get('street_address')
    city = request.form.get('city')
    state = request.form.get('state')
    postal_code = request.form.get('postal_code')

    # Capture Financial Information
    acc_number = request.form.get('acc_number')
    acc_title = request.form.get('acc_title')
    routing_number = request.form.get('routing_number')
    tax_id = request.form.get('tax_id')

    # Handle file uploads
    w9_file = request.files.get('w9_pdf')
    w9_filename = 'No file uploaded'

    store_logo = request.files.get('store_logo')
    logo_filename = 'No logo uploaded'

    if w9_file and w9_file.filename:
        w9_filename = w9_file.filename
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], w9_filename)
        w9_file.save(file_path)
        print(f"✓ W-9 File saved to: {file_path}")

    if store_logo and store_logo.filename:
        logo_filename = store_logo.filename
        logo_path = os.path.join(app.config['UPLOAD_FOLDER'], logo_filename)
        store_logo.save(logo_path)
        print(f"✓ Store Logo saved to: {logo_path}")

    # Print data to terminal
    print("\n" + "="*60)
    print("STORE PROFILE DATA RECEIVED")
    print("="*60)
    print("PERSONAL INFORMATION:")
    print(f"User: {first_name} {last_name}")
    print(f"Email: {email}")
    print(f"Phone: {phone_no}")
    print("-" * 60)
    print("STORE DETAILS:")
    print(f"Store Name: {store_name}")
    print(f"Store Description: {store_description}")
    print(f"Business Email: {business_email}")
    print(f"Phone Number: {phone_number}")
    print("-" * 60)
    print("STORE IDENTITY:")
    print(f"Store Permalink: {store_permalink}")
    print(f"Store Logo: {logo_filename}")
    print("-" * 60)
    print("STORE LOCATOR:")
    print(f"Address: {street_address}")
    print(f"City: {city}")
    print(f"State: {state}")
    print(f"Postal Code: {postal_code}")
    print("-" * 60)
    print("FINANCIAL INFORMATION:")
    print(f"Account Number: {acc_number}")
    print(f"Account Title: {acc_title}")
    print(f"Routing Number: {routing_number}")
    print(f"Tax ID: {tax_id}")
    print(f"W-9 Form: {w9_filename}")
    print("="*60 + "\n")

    # Trigger the success message
    flash("Profile and Personal Information saved!", "success")

    # Redirect back to store profile with success message
    return redirect(url_for('store_profile'))

if __name__ == '__main__':
    app.run(debug=True)
