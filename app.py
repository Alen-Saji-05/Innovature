import os
from datetime import datetime
from flask import Flask, request, jsonify, send_from_directory
from flask_sqlalchemy import SQLAlchemy
from PIL import Image

# --- Config ---
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///products.db'
app.config['UPLOAD_FOLDER'] = os.path.join(os.getcwd(), 'media')
app.config['THUMBNAIL_FOLDER'] = os.path.join(os.getcwd(), 'media', 'thumbnails')
app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024  # 5 MB limit

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}
THUMBNAIL_SIZE = (150, 150)

db = SQLAlchemy(app)

# Create folders
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['THUMBNAIL_FOLDER'], exist_ok=True)


# --- Models ---
class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    images = db.relationship('ProductImage', backref='product', cascade='all, delete')

class ProductImage(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    filename = db.Column(db.String(200), nullable=False)
    thumbnail = db.Column(db.String(200), nullable=False)
    size_kb = db.Column(db.Float)
    uploaded_at = db.Column(db.DateTime, default=datetime.utcnow)
    product_id = db.Column(db.Integer, db.ForeignKey('product.id'), nullable=False)


# --- Helpers ---
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def make_thumbnail(filepath, filename):
    """Generate a thumbnail and save it."""
    thumb_path = os.path.join(app.config['THUMBNAIL_FOLDER'], f'thumb_{filename}')
    img = Image.open(filepath)
    img.thumbnail(THUMBNAIL_SIZE)
    img.save(thumb_path)
    return f'thumb_{filename}'


# --- Routes ---

# Create a product
@app.route('/api/products', methods=['POST'])
def create_product():
    data = request.get_json()
    if not data or not data.get('name') or not data.get('price'):
        return jsonify({'error': 'name and price are required'}), 400
    product = Product(name=data['name'], price=data['price'])
    db.session.add(product)
    db.session.commit()
    return jsonify({'id': product.id, 'name': product.name, 'price': product.price}), 201

# List all products
@app.route('/api/products', methods=['GET'])
def list_products():
    products = Product.query.all()
    result = []
    for p in products:
        result.append({
            'id': p.id, 'name': p.name, 'price': p.price,
            'image_count': len(p.images)
        })
    return jsonify(result)

# Upload images to a product (multiple)
@app.route('/api/products/<int:pid>/images', methods=['POST'])
def upload_images(pid):
    product = Product.query.get_or_404(pid)
    files = request.files.getlist('images')

    if not files or files[0].filename == '':
        return jsonify({'error': 'No files selected'}), 400

    saved = []
    for file in files:
        # Validate file type
        if not allowed_file(file.filename):
            return jsonify({'error': f'File type not allowed: {file.filename}. Use: {", ".join(ALLOWED_EXTENSIONS)}'}), 400

        # Save original
        timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
        safe_name = f'{pid}_{timestamp}_{file.filename}'
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], safe_name)
        file.save(filepath)

        # Validate size (double check)
        size_kb = os.path.getsize(filepath) / 1024
        if size_kb > 5120:
            os.remove(filepath)
            return jsonify({'error': f'{file.filename} exceeds 5MB limit'}), 400

        # Generate thumbnail
        thumb_name = make_thumbnail(filepath, safe_name)

        # Save to DB
        img = ProductImage(
            filename=safe_name, thumbnail=thumb_name,
            size_kb=round(size_kb, 2), product_id=product.id
        )
        db.session.add(img)
        saved.append({'filename': safe_name, 'thumbnail': thumb_name, 'size_kb': round(size_kb, 2)})

    db.session.commit()
    return jsonify({'message': f'{len(saved)} image(s) uploaded', 'images': saved}), 201

# Get all images of a product
@app.route('/api/products/<int:pid>/images', methods=['GET'])
def get_images(pid):
    Product.query.get_or_404(pid)
    images = ProductImage.query.filter_by(product_id=pid).all()
    result = [{
        'id': img.id,
        'url': f'/media/{img.filename}',
        'thumbnail_url': f'/media/thumbnails/{img.thumbnail}',
        'size_kb': img.size_kb,
        'uploaded_at': img.uploaded_at.isoformat()
    } for img in images]
    return jsonify(result)

# Delete an image
@app.route('/api/images/<int:img_id>', methods=['DELETE'])
def delete_image(img_id):
    img = ProductImage.query.get_or_404(img_id)
    # Remove files
    try:
        os.remove(os.path.join(app.config['UPLOAD_FOLDER'], img.filename))
        os.remove(os.path.join(app.config['THUMBNAIL_FOLDER'], img.thumbnail))
    except FileNotFoundError:
        pass
    db.session.delete(img)
    db.session.commit()
    return jsonify({'message': 'Image deleted'})

# Serve media files
@app.route('/media/<path:filename>')
def serve_media(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.route('/media/thumbnails/<path:filename>')
def serve_thumbnail(filename):
    return send_from_directory(app.config['THUMBNAIL_FOLDER'], filename)

# --- Extra Feature: Image search/filter by product name ---
@app.route('/api/search', methods=['GET'])
def search_products():
    q = request.args.get('q', '')
    products = Product.query.filter(Product.name.ilike(f'%{q}%')).all()
    result = []
    for p in products:
        result.append({
            'id': p.id, 'name': p.name, 'price': p.price,
            'images': [{'url': f'/media/{i.filename}', 'thumb': f'/media/thumbnails/{i.thumbnail}'} for i in p.images]
        })
    return jsonify(result)


# --- Init DB & Run ---
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5000)
