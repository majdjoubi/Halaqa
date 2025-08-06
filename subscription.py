from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timedelta

db = SQLAlchemy()

class Subscription(db.Model):
    __tablename__ = 'subscriptions'
    
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    subscription_type = db.Column(db.String(20), nullable=False)  # single, monthly, yearly
    start_date = db.Column(db.DateTime, default=datetime.utcnow)
    end_date = db.Column(db.DateTime)
    amount_paid = db.Column(db.Float, nullable=False)
    payment_status = db.Column(db.String(20), default='pending')  # pending, completed, failed, refunded
    payment_method = db.Column(db.String(50))
    stripe_subscription_id = db.Column(db.String(100))
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Subscription {self.id}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'student_id': self.student_id,
            'subscription_type': self.subscription_type,
            'start_date': self.start_date.isoformat() if self.start_date else None,
            'end_date': self.end_date.isoformat() if self.end_date else None,
            'amount_paid': self.amount_paid,
            'payment_status': self.payment_status,
            'payment_method': self.payment_method,
            'stripe_subscription_id': self.stripe_subscription_id,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
    
    @property
    def is_expired(self):
        if not self.end_date:
            return False
        return datetime.utcnow() > self.end_date
    
    @property
    def days_remaining(self):
        if not self.end_date:
            return None
        if self.is_expired:
            return 0
        delta = self.end_date - datetime.utcnow()
        return delta.days
    
    def set_end_date_based_on_type(self):
        """تحديد تاريخ انتهاء الاشتراك بناءً على نوعه"""
        if self.subscription_type == 'monthly':
            self.end_date = self.start_date + timedelta(days=30)
        elif self.subscription_type == 'yearly':
            self.end_date = self.start_date + timedelta(days=365)
        # single sessions don't have end dates

