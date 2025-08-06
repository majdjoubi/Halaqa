from flask import Blueprint, request, jsonify
from src.models.session import Session, db
from src.models.teacher import Teacher
from src.models.user import User
from src.models.participation import Participation
from datetime import datetime, timedelta

sessions_bp = Blueprint('sessions', __name__)

@sessions_bp.route('/sessions', methods=['GET'])
def get_sessions():
    """الحصول على قائمة الجلسات"""
    try:
        # فلترة حسب الحالة
        status = request.args.get('status')
        session_type = request.args.get('type')
        teacher_id = request.args.get('teacher_id')
        is_live = request.args.get('live')
        
        query = Session.query
        
        if status:
            query = query.filter_by(status=status)
        
        if session_type:
            query = query.filter_by(session_type=session_type)
        
        if teacher_id:
            query = query.filter_by(teacher_id=teacher_id)
        
        if is_live == 'true':
            query = query.filter_by(status='active')
        
        # ترتيب حسب الوقت
        sessions = query.order_by(Session.scheduled_time).all()
        
        sessions_data = []
        for session in sessions:
            session_dict = session.to_dict()
            
            # إضافة معلومات المعلم
            teacher = Teacher.query.get(session.teacher_id)
            if teacher:
                user = User.query.get(teacher.user_id)
                session_dict['teacher'] = {
                    'id': teacher.id,
                    'name': user.full_name if user else 'غير محدد',
                    'image': user.profile_image if user else None,
                    'specialization': teacher.specialization,
                    'rating': teacher.average_rating
                }
            
            sessions_data.append(session_dict)
        
        return jsonify({
            'success': True,
            'sessions': sessions_data,
            'total': len(sessions_data)
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'خطأ في جلب الجلسات: {str(e)}'
        }), 500

@sessions_bp.route('/sessions/<int:session_id>', methods=['GET'])
def get_session(session_id):
    """الحصول على تفاصيل جلسة محددة"""
    try:
        session = Session.query.get_or_404(session_id)
        session_data = session.to_dict()
        
        # إضافة معلومات المعلم
        teacher = Teacher.query.get(session.teacher_id)
        if teacher:
            user = User.query.get(teacher.user_id)
            session_data['teacher'] = {
                'id': teacher.id,
                'name': user.full_name if user else 'غير محدد',
                'image': user.profile_image if user else None,
                'specialization': teacher.specialization,
                'rating': teacher.average_rating,
                'bio': teacher.bio
            }
        
        # إضافة قائمة المشاركين
        participations = Participation.query.filter_by(session_id=session_id).all()
        session_data['participants'] = [p.to_dict() for p in participations]
        
        return jsonify({
            'success': True,
            'session': session_data
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'خطأ في جلب بيانات الجلسة: {str(e)}'
        }), 500

@sessions_bp.route('/sessions', methods=['POST'])
def create_session():
    """إنشاء جلسة جديدة"""
    try:
        data = request.get_json()
        
        # التحقق من وجود المعلم
        teacher = Teacher.query.get(data.get('teacher_id'))
        if not teacher:
            return jsonify({
                'success': False,
                'message': 'المعلم غير موجود'
            }), 404
        
        # تحويل الوقت المجدول
        scheduled_time = datetime.fromisoformat(data['scheduled_time'].replace('Z', '+00:00'))
        
        # إنشاء الجلسة
        session = Session(
            teacher_id=data['teacher_id'],
            title=data['title'],
            description=data.get('description', ''),
            session_type=data['session_type'],
            scheduled_time=scheduled_time,
            duration_minutes=data.get('duration_minutes', 60),
            max_participants=data.get('max_participants', 30),
            price=data.get('price', 0.0),
            level=data.get('level', 'all'),
            room_id=f"room_{datetime.now().timestamp()}"
        )
        
        db.session.add(session)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'تم إنشاء الجلسة بنجاح',
            'session': session.to_dict()
        }), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': f'خطأ في إنشاء الجلسة: {str(e)}'
        }), 500

@sessions_bp.route('/sessions/<int:session_id>/join', methods=['POST'])
def join_session(session_id):
    """الانضمام إلى جلسة"""
    try:
        data = request.get_json()
        student_id = data.get('student_id')
        participation_type = data.get('participation_type', 'listener')
        
        session = Session.query.get_or_404(session_id)
        
        # التحقق من عدم امتلاء الجلسة
        if session.is_full and participation_type == 'participant':
            return jsonify({
                'success': False,
                'message': 'الجلسة ممتلئة'
            }), 400
        
        # التحقق من عدم الانضمام المسبق
        existing_participation = Participation.query.filter_by(
            session_id=session_id,
            student_id=student_id
        ).first()
        
        if existing_participation:
            return jsonify({
                'success': False,
                'message': 'أنت منضم للجلسة مسبقاً'
            }), 400
        
        # إنشاء المشاركة
        participation = Participation(
            session_id=session_id,
            student_id=student_id,
            participation_type=participation_type
        )
        
        db.session.add(participation)
        
        # تحديث عدد المشاركين
        if participation_type == 'participant':
            session.current_participants += 1
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'تم الانضمام للجلسة بنجاح',
            'participation': participation.to_dict()
        })
    
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': f'خطأ في الانضمام للجلسة: {str(e)}'
        }), 500

@sessions_bp.route('/sessions/<int:session_id>/leave', methods=['POST'])
def leave_session(session_id):
    """مغادرة الجلسة"""
    try:
        data = request.get_json()
        student_id = data.get('student_id')
        
        participation = Participation.query.filter_by(
            session_id=session_id,
            student_id=student_id
        ).first()
        
        if not participation:
            return jsonify({
                'success': False,
                'message': 'أنت غير منضم للجلسة'
            }), 400
        
        # تحديث وقت المغادرة
        participation.left_at = datetime.utcnow()
        
        # تحديث عدد المشاركين
        session = Session.query.get(session_id)
        if participation.participation_type == 'participant':
            session.current_participants = max(0, session.current_participants - 1)
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'تم مغادرة الجلسة بنجاح'
        })
    
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': f'خطأ في مغادرة الجلسة: {str(e)}'
        }), 500

@sessions_bp.route('/sessions/<int:session_id>/start', methods=['POST'])
def start_session(session_id):
    """بدء الجلسة"""
    try:
        session = Session.query.get_or_404(session_id)
        session.status = 'active'
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'تم بدء الجلسة بنجاح'
        })
    
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': f'خطأ في بدء الجلسة: {str(e)}'
        }), 500

@sessions_bp.route('/sessions/<int:session_id>/end', methods=['POST'])
def end_session(session_id):
    """إنهاء الجلسة"""
    try:
        session = Session.query.get_or_404(session_id)
        session.status = 'completed'
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'تم إنهاء الجلسة بنجاح'
        })
    
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': f'خطأ في إنهاء الجلسة: {str(e)}'
        }), 500

