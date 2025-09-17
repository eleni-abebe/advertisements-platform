from flask import Blueprint, request, jsonify
from src.models.user import db, User
from src.models.ad import Ad
import json

ad_bp = Blueprint('ad', __name__)

@ad_bp.route('/ads', methods=['GET'])
def get_ads():
    """Get all ads with optional filtering and pagination"""
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 20, type=int)
        category = request.args.get('category')
        location = request.args.get('location')
        search = request.args.get('search')
        
        query = Ad.query
        
        # Apply filters
        if category:
            query = query.filter(Ad.category.ilike(f'%{category}%'))
        if location:
            query = query.filter(Ad.location.ilike(f'%{location}%'))
        if search:
            query = query.filter(
                (Ad.title.ilike(f'%{search}%')) | 
                (Ad.description.ilike(f'%{search}%'))
            )
        
        # Order by creation date (newest first)
        query = query.order_by(Ad.created_at.desc())
        
        # Paginate
        ads = query.paginate(
            page=page, 
            per_page=per_page, 
            error_out=False
        )
        
        return jsonify({
            'ads': [ad.to_dict() for ad in ads.items],
            'total': ads.total,
            'pages': ads.pages,
            'current_page': page,
            'per_page': per_page
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@ad_bp.route('/ads/<int:ad_id>', methods=['GET'])
def get_ad(ad_id):
    """Get a single ad by ID and increment view count"""
    try:
        ad = Ad.query.get_or_404(ad_id)
        
        # Increment view count
        ad.views += 1
        db.session.commit()
        
        return jsonify(ad.to_dict())
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@ad_bp.route('/ads', methods=['POST'])
def create_ad():
    """Create a new ad"""
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['title', 'description', 'price', 'category', 'condition', 'location', 'user_id']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        # Create new ad
        ad = Ad(
            title=data['title'],
            description=data['description'],
            price=float(data['price']),
            category=data['category'],
            subcategory=data.get('subcategory'),
            condition=data['condition'],
            location=data['location'],
            images=json.dumps(data.get('images', [])),
            user_id=data['user_id']
        )
        
        db.session.add(ad)
        db.session.commit()
        
        return jsonify(ad.to_dict()), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@ad_bp.route('/ads/<int:ad_id>', methods=['PUT'])
def update_ad(ad_id):
    """Update an existing ad"""
    try:
        ad = Ad.query.get_or_404(ad_id)
        data = request.get_json()
        
        # Update fields if provided
        if 'title' in data:
            ad.title = data['title']
        if 'description' in data:
            ad.description = data['description']
        if 'price' in data:
            ad.price = float(data['price'])
        if 'category' in data:
            ad.category = data['category']
        if 'subcategory' in data:
            ad.subcategory = data['subcategory']
        if 'condition' in data:
            ad.condition = data['condition']
        if 'location' in data:
            ad.location = data['location']
        if 'images' in data:
            ad.images = json.dumps(data['images'])
        
        db.session.commit()
        
        return jsonify(ad.to_dict())
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@ad_bp.route('/ads/<int:ad_id>', methods=['DELETE'])
def delete_ad(ad_id):
    """Delete an ad"""
    try:
        ad = Ad.query.get_or_404(ad_id)
        db.session.delete(ad)
        db.session.commit()
        
        return jsonify({'message': 'Ad deleted successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

