# app.py
# Main Flask application for the Inventory Management System
# Handles all routes: authentication, dashboard, and CRUD operations

from flask import Flask, render_template, request, redirect, url_for, flash, session
from functools import wraps
from config import Config
from models import get_db_connection, init_db

# Initialize Flask app
app = Flask(__name__)
app.config.from_object(Config)


# ============================================================
# Authentication Decorator
# ============================================================
def login_required(f):
    """Decorator to protect routes that require authentication."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'logged_in' not in session:
            flash('Please log in to access this page.', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function


# ============================================================
# Authentication Routes
# ============================================================
@app.route('/')
def index():
    """Redirect to login page."""
    return redirect(url_for('login'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    """Handle admin login."""
    if 'logged_in' in session:
        return redirect(url_for('dashboard'))

    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()

        # Validate credentials against config
        if username == Config.ADMIN_USERNAME and password == Config.ADMIN_PASSWORD:
            session['logged_in'] = True
            session['username'] = username
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password.', 'danger')

    return render_template('login.html')


@app.route('/logout')
def logout():
    """Handle logout by clearing the session."""
    session.clear()
    flash('You have been logged out.', 'info')
    return redirect(url_for('login'))


# ============================================================
# Dashboard Route
# ============================================================
@app.route('/dashboard')
@login_required
def dashboard():
    """Display dashboard with summary statistics."""
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Get total products count
    cursor.execute("SELECT COUNT(*) as total FROM products")
    total_products = cursor.fetchone()['total']

    # Get total unique categories count
    cursor.execute("SELECT COUNT(DISTINCT category) as total FROM products")
    total_categories = cursor.fetchone()['total']

    # Get low stock items (quantity < 10)
    cursor.execute("SELECT COUNT(*) as total FROM products WHERE quantity < 10")
    low_stock = cursor.fetchone()['total']

    cursor.close()
    conn.close()

    return render_template('dashboard.html',
                           total_products=total_products,
                           total_categories=total_categories,
                           low_stock=low_stock)


# ============================================================
# Product CRUD Routes
# ============================================================

@app.route('/products')
@login_required
def products():
    """Display all products with optional search functionality."""
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Get search query from URL parameters
    search = request.args.get('search', '').strip()

    if search:
        # Search by product name or category
        query = """
            SELECT * FROM products
            WHERE product_name LIKE %s OR category LIKE %s
            ORDER BY id DESC
        """
        search_param = f'%{search}%'
        cursor.execute(query, (search_param, search_param))
    else:
        cursor.execute("SELECT * FROM products ORDER BY id DESC")

    products_list = cursor.fetchall()
    cursor.close()
    conn.close()

    return render_template('products.html', products=products_list, search=search)


@app.route('/products/add', methods=['GET', 'POST'])
@login_required
def add_product():
    """Add a new product to the inventory."""
    if request.method == 'POST':
        # Get form data
        product_name = request.form.get('product_name', '').strip()
        category = request.form.get('category', '').strip()
        quantity = request.form.get('quantity', '').strip()
        price = request.form.get('price', '').strip()
        supplier = request.form.get('supplier', '').strip()

        # Server-side validation
        errors = []
        if not product_name:
            errors.append('Product Name is required.')
        if not category:
            errors.append('Category is required.')
        if not quantity:
            errors.append('Quantity is required.')
        elif not quantity.isdigit() or int(quantity) < 0:
            errors.append('Quantity must be a non-negative number.')
        if not price:
            errors.append('Price is required.')
        else:
            try:
                price_val = float(price)
                if price_val <= 0:
                    errors.append('Price must be a positive number.')
            except ValueError:
                errors.append('Price must be a valid number.')
        if not supplier:
            errors.append('Supplier is required.')

        if errors:
            for error in errors:
                flash(error, 'danger')
            return render_template('add_product.html',
                                   product_name=product_name,
                                   category=category,
                                   quantity=quantity,
                                   price=price,
                                   supplier=supplier)

        # Insert product into database
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO products (product_name, category, quantity, price, supplier)
            VALUES (%s, %s, %s, %s, %s)
        """, (product_name, category, int(quantity), float(price), supplier))
        conn.commit()
        cursor.close()
        conn.close()

        flash('Product added successfully!', 'success')
        return redirect(url_for('products'))

    return render_template('add_product.html')


@app.route('/products/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_product(id):
    """Edit an existing product."""
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == 'POST':
        # Get form data
        product_name = request.form.get('product_name', '').strip()
        category = request.form.get('category', '').strip()
        quantity = request.form.get('quantity', '').strip()
        price = request.form.get('price', '').strip()
        supplier = request.form.get('supplier', '').strip()

        # Server-side validation
        errors = []
        if not product_name:
            errors.append('Product Name is required.')
        if not category:
            errors.append('Category is required.')
        if not quantity:
            errors.append('Quantity is required.')
        elif not quantity.isdigit() or int(quantity) < 0:
            errors.append('Quantity must be a non-negative number.')
        if not price:
            errors.append('Price is required.')
        else:
            try:
                price_val = float(price)
                if price_val <= 0:
                    errors.append('Price must be a positive number.')
            except ValueError:
                errors.append('Price must be a valid number.')
        if not supplier:
            errors.append('Supplier is required.')

        if errors:
            for error in errors:
                flash(error, 'danger')
            product = {
                'id': id,
                'product_name': product_name,
                'category': category,
                'quantity': quantity,
                'price': price,
                'supplier': supplier
            }
            cursor.close()
            conn.close()
            return render_template('edit_product.html', product=product)

        # Update product in database
        cursor.execute("""
            UPDATE products
            SET product_name = %s, category = %s, quantity = %s, price = %s, supplier = %s
            WHERE id = %s
        """, (product_name, category, int(quantity), float(price), supplier, id))
        conn.commit()
        cursor.close()
        conn.close()

        flash('Product updated successfully!', 'success')
        return redirect(url_for('products'))

    # GET request - fetch existing product data
    cursor.execute("SELECT * FROM products WHERE id = %s", (id,))
    product = cursor.fetchone()
    cursor.close()
    conn.close()

    if not product:
        flash('Product not found.', 'danger')
        return redirect(url_for('products'))

    return render_template('edit_product.html', product=product)


@app.route('/products/delete/<int:id>', methods=['POST'])
@login_required
def delete_product(id):
    """Delete a product from the inventory."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM products WHERE id = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()

    flash('Product deleted successfully!', 'success')
    return redirect(url_for('products'))


# ============================================================
# Run the Application
# ============================================================
if __name__ == '__main__':
    # Initialize the database on first run
    init_db()
    app.run(debug=True, port=5000)
