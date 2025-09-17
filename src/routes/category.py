from flask import Blueprint, request, jsonify
from src.models.user import db
from src.models.category import Category, Subcategory

category_bp = Blueprint('category', __name__)

@category_bp.route('/categories', methods=['GET'])
def get_categories():
    """Get all categories with their subcategories"""
    try:
        categories = Category.query.all()
        result = []
        
        for category in categories:
            category_data = category.to_dict()
            category_data['subcategories'] = [sub.to_dict() for sub in category.subcategories]
            result.append(category_data)
        
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@category_bp.route('/categories', methods=['POST'])
def create_category():
    """Create a new category"""
    try:
        data = request.get_json()
        
        if 'name' not in data:
            return jsonify({'error': 'Missing required field: name'}), 400
        
        category = Category(
            name=data['name'],
            icon=data.get('icon')
        )
        
        db.session.add(category)
        db.session.commit()
        
        return jsonify(category.to_dict()), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@category_bp.route('/subcategories', methods=['POST'])
def create_subcategory():
    """Create a new subcategory"""
    try:
        data = request.get_json()
        
        required_fields = ['name', 'category_id']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        subcategory = Subcategory(
            name=data['name'],
            category_id=data['category_id']
        )
        
        db.session.add(subcategory)
        db.session.commit()
        
        return jsonify(subcategory.to_dict()), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@category_bp.route('/categories/seed', methods=['POST'])
def seed_categories():
    """Seed the database with initial categories (for development)"""
    try:
        # Check if categories already exist
        if Category.query.count() > 0:
            return jsonify({'message': 'Categories already exist'}), 200
        
        # Create categories based on Jiji analysis
        categories_data = [
            {'name': 'Vehicles', 'icon': 'car'},
            {'name': 'Property', 'icon': 'home'},
            {'name': 'Mobile Phones & Tablets', 'icon': 'phone'},
            {'name': 'Electronics', 'icon': 'laptop'},
            {'name': 'Home, Furniture & Appliances', 'icon': 'sofa'},
            {'name': 'Beauty & Personal Care', 'icon': 'beauty'},
            {'name': 'Fashion', 'icon': 'shirt'},
            {'name': 'Leisure & Activities', 'icon': 'sports'},
            {'name': 'Seeking Work CVs', 'icon': 'work'},
            {'name': 'Services', 'icon': 'service'},
            {'name': 'Jobs', 'icon': 'briefcase'},
            {'name': 'Babies & Kids', 'icon': 'baby'},
            {'name': 'Animals & Pets', 'icon': 'pet'},
            {'name': 'Food, Agriculture & Farming', 'icon': 'agriculture'}
        ]
        
        for cat_data in categories_data:
            category = Category(name=cat_data['name'], icon=cat_data['icon'])
            db.session.add(category)
        
        db.session.commit()
        
        return jsonify({'message': 'Categories seeded successfully'}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

