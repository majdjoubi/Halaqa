from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Session(db.Model):
    __tablename__ = 'sessions'
    
    id = db.Column(db.Integer, primary_key=True)
    teacher_id = db.Column(db.Integer, db.ForeignKey('teachers.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    session_type = db.Column(db.String(20), nullable=False)  # group, private
    scheduled_time = db.Column(db.DateTime, nullable=False)
    duration_minutes = db.Column(db.Integer, default=60)
    max_participants = db.Column(db.Integer, default=30)
    current_participants = db.Column(db.Integer, default=0)
    price = db.Column(db.Float, default=0.0)
    status = db.Column(db.String(20), default='scheduled')  # scheduled, active, completed, cancelled
    room_id = db.Column(db.String(100))
    level = db.Column(db.String(50))  # beginner, intermediate, advanced, all
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Session {self.title}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'teacher_id': self.teacher_id,
            'title': self.title,
            'description': self.description,
            'session_type': self.session_type,
            'scheduled_time': self.scheduled_time.isoformat() if self.scheduled_time else None,
            'duration_minutes': self.duration_minutes,
            'max_participants': self.max_participants,
            'current_participants': self.current_participants,
            'price': self.price,
            'status': self.status,
            'room_id': self.room_id,
            'level': self.level,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
    
    @property
    def is_full(self):
        return self.current_participants >= self.max_participants
    
    @property
    def is_live(self):
        return self.status == 'active'
    
    @property
    def participation_percentage(self):
        if self.max_participants == 0:
            return 0
        return (self.current_participants / self.max_participants) * 100

