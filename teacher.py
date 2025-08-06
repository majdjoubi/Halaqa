from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import json

db = SQLAlchemy()

class Teacher(db.Model):
    __tablename__ = 'teachers'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    bio = db.Column(db.Text)
    qualifications = db.Column(db.Text)
    certificates = db.Column(db.Text)  # JSON string
    approval_status = db.Column(db.String(20), default='pending')  # pending, approved, rejected
    rating_voice = db.Column(db.Float, default=0.0)
    rating_explanation = db.Column(db.Float, default=0.0)
    rating_tajweed = db.Column(db.Float, default=0.0)
    total_students = db.Column(db.Integer, default=0)
    total_sessions = db.Column(db.Integer, default=0)
    hourly_rate = db.Column(db.Float, default=0.0)
    weekly_schedule = db.Column(db.Text)  # JSON string
    specialization = db.Column(db.String(100))
    experience_years = db.Column(db.Integer, default=0)
    languages = db.Column(db.Text)  # JSON string
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Teacher {self.id}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'bio': self.bio,
            'qualifications': self.qualifications,
            'certificates': json.loads(self.certificates) if self.certificates else [],
            'approval_status': self.approval_status,
            'rating_voice': self.rating_voice,
            'rating_explanation': self.rating_explanation,
            'rating_tajweed': self.rating_tajweed,
            'total_students': self.total_students,
            'total_sessions': self.total_sessions,
            'hourly_rate': self.hourly_rate,
            'weekly_schedule': json.loads(self.weekly_schedule) if self.weekly_schedule else {},
            'specialization': self.specialization,
            'experience_years': self.experience_years,
            'languages': json.loads(self.languages) if self.languages else [],
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
    
    @property
    def average_rating(self):
        ratings = [self.rating_voice, self.rating_explanation, self.rating_tajweed]
        valid_ratings = [r for r in ratings if r > 0]
        return sum(valid_ratings) / len(valid_ratings) if valid_ratings else 0.0

