from flask import Blueprint, request, jsonify
from src.models.subscription import Subscription, db
from src.models.user import User
from datetime import datetime

payments_bp = Blueprint('payments', __name__)

@payments_bp.route('/payments/create-subscription', methods=['POST'])
def create_subscription():
    """إنشاء اشتراك جديد"""
    try:
        data = request.get_json()
        
        # التحقق من البيانات المطلوبة
        required_fields = ['student_id', 'subscription_type', 'amount_paid']
        for field in required_fields:
            if not data.get(field):
                return jsonify({
                    'success': False,
                    'message': f'الحقل {field} مطلوب'
                }), 400
        
        # التحقق من وجود المستخدم
        user = User.query.get(data['student_id'])
        if not user:
            return jsonify({
                'success': False,
                'message': 'المستخدم غير موجود'
            }), 404
        
        # التحقق من صحة نوع الاشتراك
        valid_types = ['single', 'monthly', 'yearly']
        if data['subscription_type'] not in valid_types:
            return jsonify({
                'success': False,
                'message': 'نوع الاشتراك غير صحيح'
            }), 400
        
        # إنشاء الاشتراك
        subscription = Subscription(
            student_id=data['student_id'],
            subscription_type=data['subscription_type'],
            amount_paid=data['amount_paid'],
            payment_method=data.get('payment_method', 'stripe'),
            stripe_subscription_id=data.get('stripe_subscription_id')
        )
        
        # تحديد تاريخ الانتهاء
        subscription.set_end_date_based_on_type()
        
        db.session.add(subscription)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'تم إنشاء الاشتراك بنجاح',
            'subscription': subscription.to_dict()
        }), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': f'خطأ في إنشاء الاشتراك: {str(e)}'
        }), 500

@payments_bp.route('/payments/subscriptions/<int:user_id>', methods=['GET'])
def get_user_subscriptions(user_id):
    """الحصول على اشتراكات المستخدم"""
    try:
        subscriptions = Subscription.query.filter_by(student_id=user_id).order_by(
            Subscription.created_at.desc()
        ).all()
        
        return jsonify({
            'success': True,
            'subscriptions': [sub.to_dict() for sub in subscriptions],
            'total': len(subscriptions)
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'خطأ في جلب الاشتراكات: {str(e)}'
        }), 500

@payments_bp.route('/payments/subscriptions/<int:subscription_id>/confirm', methods=['POST'])
def confirm_payment(subscription_id):
    """تأكيد الدفع"""
    try:
        subscription = Subscription.query.get_or_404(subscription_id)
        
        data = request.get_json()
        payment_id = data.get('payment_id')
        
        if not payment_id:
            return jsonify({
                'success': False,
                'message': 'معرف الدفع مطلوب'
            }), 400
        
        # تحديث حالة الدفع
        subscription.payment_status = 'completed'
        subscription.stripe_subscription_id = payment_id
        subscription.is_active = True
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'تم تأكيد الدفع بنجاح',
            'subscription': subscription.to_dict()
        })
    
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': f'خطأ في تأكيد الدفع: {str(e)}'
        }), 500

@payments_bp.route('/payments/subscriptions/<int:subscription_id>/cancel', methods=['POST'])
def cancel_subscription(subscription_id):
    """إلغاء الاشتراك"""
    try:
        subscription = Subscription.query.get_or_404(subscription_id)
        
        subscription.is_active = False
        subscription.payment_status = 'cancelled'
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'تم إلغاء الاشتراك بنجاح'
        })
    
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': f'خطأ في إلغاء الاشتراك: {str(e)}'
        }), 500

@payments_bp.route('/payments/pricing', methods=['GET'])
def get_pricing():
    """الحصول على أسعار الاشتراكات"""
    try:
        pricing = {
            'single': {
                'name': 'جلسة واحدة',
                'price': 15,
                'currency': 'USD',
                'features': [
                    'جلسة واحدة مع المعلم',
                    'مدة 60 دقيقة',
                    'إمكانية الاستماع والمشاركة',
                    'تسجيل الجلسة'
                ]
            },
            'monthly': {
                'name': 'اشتراك شهري',
                'price': 49,
                'currency': 'USD',
                'features': [
                    'جلسات غير محدودة',
                    'الوصول لجميع المعلمين',
                    'جلسات جماعية وفردية',
                    'تسجيلات الجلسات',
                    'دعم فني 24/7'
                ]
            },
            'yearly': {
                'name': 'اشتراك سنوي',
                'price': 499,
                'currency': 'USD',
                'original_price': 588,
                'discount': '15%',
                'features': [
                    'جلسات غير محدودة',
                    'الوصول لجميع المعلمين',
                    'جلسات جماعية وفردية',
                    'تسجيلات الجلسات',
                    'دعم فني 24/7',
                    'شهادات معتمدة',
                    'جلسات خاصة مجانية شهرياً'
                ]
            }
        }
        
        return jsonify({
            'success': True,
            'pricing': pricing
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'خطأ في جلب الأسعار: {str(e)}'
        }), 500

@payments_bp.route('/payments/stats', methods=['GET'])
def get_payment_stats():
    """إحصائيات الدفع (للإدارة)"""
    try:
        # إجمالي الإيرادات
        total_revenue = db.session.query(db.func.sum(Subscription.amount_paid)).filter_by(
            payment_status='completed'
        ).scalar() or 0
        
        # عدد الاشتراكات النشطة
        active_subscriptions = Subscription.query.filter_by(
            is_active=True,
            payment_status='completed'
        ).count()
        
        # الاشتراكات هذا الشهر
        current_month = datetime.now().replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        monthly_subscriptions = Subscription.query.filter(
            Subscription.created_at >= current_month,
            Subscription.payment_status == 'completed'
        ).count()
        
        # الإيرادات هذا الشهر
        monthly_revenue = db.session.query(db.func.sum(Subscription.amount_paid)).filter(
            Subscription.created_at >= current_month,
            Subscription.payment_status == 'completed'
        ).scalar() or 0
        
        return jsonify({
            'success': True,
            'stats': {
                'total_revenue': total_revenue,
                'active_subscriptions': active_subscriptions,
                'monthly_subscriptions': monthly_subscriptions,
                'monthly_revenue': monthly_revenue
            }
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'خطأ في جلب الإحصائيات: {str(e)}'
        }), 500

