from flask import Blueprint, request, jsonify
from src.models.user import User, db
from src.models.teacher import Teacher
from src.models.session import Session
import json

teachers_bp = Blueprint('teachers', __name__)

@teachers_bp.route('/teachers', methods=['GET'])
def get_teachers():
    """الحصول على قائمة المعلمين المعتمدين"""
    try:
        # فلترة حسب الحالة
        status = request.args.get('status', 'approved')
        country = request.args.get('country')
        specialization = request.args.get('specialization')
        
        query = Teacher.query.filter_by(approval_status=status)
        
        if country:
            query = query.join(User).filter(User.country == country)
        
        if specialization:
            query = query.filter(Teacher.specialization.contains(specialization))
        
        teachers = query.all()
        
        teachers_data = []
        for teacher in teachers:
            teacher_dict = teacher.to_dict()
            # إضافة معلومات المستخدم
            user = User.query.get(teacher.user_id)
            if user:
                teacher_dict['user'] = user.to_dict()
            teachers_data.append(teacher_dict)
        
        return jsonify({
            'success': True,
            'teachers': teachers_data,
            'total': len(teachers_data)
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'خطأ في جلب المعلمين: {str(e)}'
        }), 500

@teachers_bp.route('/teachers/<int:teacher_id>', methods=['GET'])
def get_teacher(teacher_id):
    """الحصول على تفاصيل معلم محدد"""
    try:
        teacher = Teacher.query.get_or_404(teacher_id)
        user = User.query.get(teacher.user_id)
        
        teacher_data = teacher.to_dict()
        if user:
            teacher_data['user'] = user.to_dict()
        
        # الحصول على الجلسات القادمة
        upcoming_sessions = Session.query.filter_by(
            teacher_id=teacher_id,
            status='scheduled'
        ).order_by(Session.scheduled_time).limit(5).all()
        
        teacher_data['upcoming_sessions'] = [session.to_dict() for session in upcoming_sessions]
        
        return jsonify({
            'success': True,
            'teacher': teacher_data
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'خطأ في جلب بيانات المعلم: {str(e)}'
        }), 500

@teachers_bp.route('/teachers', methods=['POST'])
def create_teacher():
    """إنشاء ملف معلم جديد"""
    try:
        data = request.get_json()
        
        # التحقق من وجود المستخدم
        user = User.query.get(data.get('user_id'))
        if not user:
            return jsonify({
                'success': False,
                'message': 'المستخدم غير موجود'
            }), 404
        
        # التحقق من عدم وجود ملف معلم مسبقاً
        existing_teacher = Teacher.query.filter_by(user_id=user.id).first()
        if existing_teacher:
            return jsonify({
                'success': False,
                'message': 'ملف المعلم موجود مسبقاً'
            }), 400
        
        # إنشاء ملف المعلم
        teacher = Teacher(
            user_id=user.id,
            bio=data.get('bio', ''),
            qualifications=data.get('qualifications', ''),
            certificates=json.dumps(data.get('certificates', [])),
            specialization=data.get('specialization', ''),
            experience_years=data.get('experience_years', 0),
            hourly_rate=data.get('hourly_rate', 0.0),
            languages=json.dumps(data.get('languages', [])),
            weekly_schedule=json.dumps(data.get('weekly_schedule', {}))
        )
        
        db.session.add(teacher)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'تم إنشاء ملف المعلم بنجاح',
            'teacher': teacher.to_dict()
        }), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': f'خطأ في إنشاء ملف المعلم: {str(e)}'
        }), 500

@teachers_bp.route('/teachers/<int:teacher_id>', methods=['PUT'])
def update_teacher(teacher_id):
    """تحديث بيانات المعلم"""
    try:
        teacher = Teacher.query.get_or_404(teacher_id)
        data = request.get_json()
        
        # تحديث البيانات
        if 'bio' in data:
            teacher.bio = data['bio']
        if 'qualifications' in data:
            teacher.qualifications = data['qualifications']
        if 'certificates' in data:
            teacher.certificates = json.dumps(data['certificates'])
        if 'specialization' in data:
            teacher.specialization = data['specialization']
        if 'experience_years' in data:
            teacher.experience_years = data['experience_years']
        if 'hourly_rate' in data:
            teacher.hourly_rate = data['hourly_rate']
        if 'languages' in data:
            teacher.languages = json.dumps(data['languages'])
        if 'weekly_schedule' in data:
            teacher.weekly_schedule = json.dumps(data['weekly_schedule'])
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'تم تحديث بيانات المعلم بنجاح',
            'teacher': teacher.to_dict()
        })
    
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': f'خطأ في تحديث بيانات المعلم: {str(e)}'
        }), 500

@teachers_bp.route('/teachers/<int:teacher_id>/approve', methods=['POST'])
def approve_teacher(teacher_id):
    """الموافقة على طلب المعلم"""
    try:
        teacher = Teacher.query.get_or_404(teacher_id)
        teacher.approval_status = 'approved'
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'تم الموافقة على المعلم بنجاح'
        })
    
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': f'خطأ في الموافقة على المعلم: {str(e)}'
        }), 500

@teachers_bp.route('/teachers/<int:teacher_id>/reject', methods=['POST'])
def reject_teacher(teacher_id):
    """رفض طلب المعلم"""
    try:
        teacher = Teacher.query.get_or_404(teacher_id)
        teacher.approval_status = 'rejected'
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'تم رفض طلب المعلم'
        })
    
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': f'خطأ في رفض طلب المعلم: {str(e)}'
        }), 500

