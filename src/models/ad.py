from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from src.models.user import db

class Ad(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    price = db.Column(db.Float, nullable=False)
    category = db.Column(db.String(100), nullable=False)
    subcategory = db.Column(db.String(100), nullable=True)
    condition = db.Column(db.String(50), nullable=False)  # New, Used, Local Used
    location = db.Column(db.String(100), nullable=False)
    images = db.Column(db.Text, nullable=True)  # JSON string of image URLs
    views = db.Column(db.Integer, default=0)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationship with User
    user = db.relationship('User', backref=db.backref('ads', lazy=True))

    def __repr__(self):
        return f'<Ad {self.title}>'

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'price': self.price,
            'category': self.category,
            'subcategory': self.subcategory,
            'condition': self.condition,
            'location': self.location,
            'images': self.images,
            'views': self.views,
            'user_id': self.user_id,
            'seller_name': self.user.username if self.user else None,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }

