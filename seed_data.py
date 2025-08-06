"""
ملف لإدخال البيانات التجريبية في قاعدة البيانات
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from src.models.user import User, db
from src.models.teacher import Teacher
from src.models.session import Session
from src.models.participation import Participation
from src.models.subscription import Subscription
from datetime import datetime, timedelta
import json

def create_sample_data():
    """إنشاء بيانات تجريبية"""
    
    # إنشاء المستخدمين
    users_data = [
        {
            'email': 'ahmed.mohamed@example.com',
            'password': 'password123',
            'first_name': 'أحمد',
            'last_name': 'محمد',
            'user_type': 'teacher',
            'country': 'مصر'
        },
        {
            'email': 'fatima.ahmed@example.com',
            'password': 'password123',
            'first_name': 'فاطمة',
            'last_name': 'أحمد',
            'user_type': 'teacher',
            'country': 'السعودية'
        },
        {
            'email': 'mohamed.ali@example.com',
            'password': 'password123',
            'first_name': 'محمد',
            'last_name': 'علي',
            'user_type': 'teacher',
            'country': 'الأردن'
        },
        {
            'email': 'student1@example.com',
            'password': 'password123',
            'first_name': 'عبدالله',
            'last_name': 'أحمد',
            'user_type': 'student',
            'country': 'الإمارات'
        },
        {
            'email': 'student2@example.com',
            'password': 'password123',
            'first_name': 'مريم',
            'last_name': 'محمد',
            'user_type': 'student',
            'country': 'الكويت'
        }
    ]
    
    users = []
    for user_data in users_data:
        user = User(
            email=user_data['email'],
            first_name=user_data['first_name'],
            last_name=user_data['last_name'],
            user_type=user_data['user_type'],
            country=user_data['country'],
            is_active=True,
            email_verified=True
        )
        user.set_password(user_data['password'])
        users.append(user)
        db.session.add(user)
    
    db.session.commit()
    
    # إنشاء ملفات المعلمين
    teachers_data = [
        {
            'user_id': users[0].id,
            'bio': 'معلم قرآن كريم بخبرة 15 سنة في التحفيظ والتجويد',
            'qualifications': 'دكتوراه في علوم القرآن من جامعة الأزهر',
            'certificates': ['إجازة في القراءات العشر', 'دكتوراه في علوم القرآن'],
            'specialization': 'تحفيظ وتجويد',
            'experience_years': 15,
            'hourly_rate': 25.0,
            'languages': ['العربية', 'الإنجليزية'],
            'approval_status': 'approved',
            'rating_voice': 4.9,
            'rating_explanation': 4.8,
            'rating_tajweed': 4.9,
            'total_students': 1250,
            'total_sessions': 3400
        },
        {
            'user_id': users[1].id,
            'bio': 'معلمة قرآن متخصصة في تعليم النساء والفتيات',
            'qualifications': 'ماجستير في التجويد من الجامعة الإسلامية',
            'certificates': ['إجازة في رواية حفص', 'ماجستير في التجويد'],
            'specialization': 'تجويد للنساء',
            'experience_years': 12,
            'hourly_rate': 30.0,
            'languages': ['العربية'],
            'approval_status': 'approved',
            'rating_voice': 4.8,
            'rating_explanation': 4.7,
            'rating_tajweed': 4.9,
            'total_students': 890,
            'total_sessions': 2100
        },
        {
            'user_id': users[2].id,
            'bio': 'معلم قرآن متخصص في تعليم الأطفال والناشئة',
            'qualifications': 'دبلوم في التربية الإسلامية',
            'certificates': ['إجازة في التحفيظ', 'دبلوم في التربية الإسلامية'],
            'specialization': 'تحفيظ للأطفال',
            'experience_years': 10,
            'hourly_rate': 20.0,
            'languages': ['العربية', 'الفرنسية'],
            'approval_status': 'approved',
            'rating_voice': 4.7,
            'rating_explanation': 4.6,
            'rating_tajweed': 4.8,
            'total_students': 650,
            'total_sessions': 1800
        }
    ]
    
    teachers = []
    for teacher_data in teachers_data:
        teacher = Teacher(
            user_id=teacher_data['user_id'],
            bio=teacher_data['bio'],
            qualifications=teacher_data['qualifications'],
            certificates=json.dumps(teacher_data['certificates']),
            specialization=teacher_data['specialization'],
            experience_years=teacher_data['experience_years'],
            hourly_rate=teacher_data['hourly_rate'],
            languages=json.dumps(teacher_data['languages']),
            approval_status=teacher_data['approval_status'],
            rating_voice=teacher_data['rating_voice'],
            rating_explanation=teacher_data['rating_explanation'],
            rating_tajweed=teacher_data['rating_tajweed'],
            total_students=teacher_data['total_students'],
            total_sessions=teacher_data['total_sessions']
        )
        teachers.append(teacher)
        db.session.add(teacher)
    
    db.session.commit()
    
    # إنشاء الجلسات
    sessions_data = [
        {
            'teacher_id': teachers[0].id,
            'title': 'تحفيظ سورة البقرة - الجزء الأول',
            'description': 'حلقة تحفيظ لسورة البقرة مع التركيز على التجويد الصحيح',
            'session_type': 'group',
            'scheduled_time': datetime.now() + timedelta(hours=1),
            'duration_minutes': 60,
            'max_participants': 30,
            'current_participants': 24,
            'price': 0.0,
            'status': 'active',
            'level': 'مبتدئ'
        },
        {
            'teacher_id': teachers[1].id,
            'title': 'تجويد وتلاوة - سورة الكهف',
            'description': 'تعلم أحكام التجويد من خلال سورة الكهف',
            'session_type': 'group',
            'scheduled_time': datetime.now() + timedelta(hours=2),
            'duration_minutes': 45,
            'max_participants': 25,
            'current_participants': 18,
            'price': 0.0,
            'status': 'active',
            'level': 'متوسط'
        },
        {
            'teacher_id': teachers[2].id,
            'title': 'مراجعة الحفظ - جزء عم',
            'description': 'مراجعة وتثبيت حفظ جزء عم للأطفال',
            'session_type': 'group',
            'scheduled_time': datetime.now() + timedelta(hours=3),
            'duration_minutes': 30,
            'max_participants': 20,
            'current_participants': 12,
            'price': 0.0,
            'status': 'scheduled',
            'level': 'جميع المستويات'
        }
    ]
    
    sessions = []
    for session_data in sessions_data:
        session = Session(
            teacher_id=session_data['teacher_id'],
            title=session_data['title'],
            description=session_data['description'],
            session_type=session_data['session_type'],
            scheduled_time=session_data['scheduled_time'],
            duration_minutes=session_data['duration_minutes'],
            max_participants=session_data['max_participants'],
            current_participants=session_data['current_participants'],
            price=session_data['price'],
            status=session_data['status'],
            level=session_data['level'],
            room_id=f"room_{session_data['teacher_id']}_{datetime.now().timestamp()}"
        )
        sessions.append(session)
        db.session.add(session)
    
    db.session.commit()
    
    # إنشاء مشاركات تجريبية
    participations = [
        Participation(
            session_id=sessions[0].id,
            student_id=users[3].id,
            participation_type='participant'
        ),
        Participation(
            session_id=sessions[1].id,
            student_id=users[4].id,
            participation_type='listener'
        )
    ]
    
    for participation in participations:
        db.session.add(participation)
    
    db.session.commit()
    
    print("تم إنشاء البيانات التجريبية بنجاح!")
    print(f"المستخدمون: {len(users)}")
    print(f"المعلمون: {len(teachers)}")
    print(f"الجلسات: {len(sessions)}")
    print(f"المشاركات: {len(participations)}")

if __name__ == '__main__':
    from src.main import app
    with app.app_context():
        create_sample_data()

