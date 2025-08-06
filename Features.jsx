import { Card, CardContent } from '@/components/ui/card'
import { Mic, Users, Shield, Clock, BookOpen, Award } from 'lucide-react'

const Features = () => {
  const features = [
    {
      icon: <Mic className="h-8 w-8" />,
      title: "جلسات صوتية عالية الجودة",
      description: "تقنية صوت متقدمة تضمن وضوح التلاوة والتجويد مع إمكانية التفاعل المباشر مع المعلم",
      color: "bg-blue-500"
    },
    {
      icon: <Users className="h-8 w-8" />,
      title: "حلقات جماعية وفردية",
      description: "اختر بين الحلقات الجماعية للتعلم مع الآخرين أو الجلسات الفردية للتركيز الشخصي",
      color: "bg-green-500"
    },
    {
      icon: <Shield className="h-8 w-8" />,
      title: "معلمون مؤهلون ومعتمدون",
      description: "جميع معلمينا حاصلون على إجازات معتمدة في القرآن الكريم والتجويد من مؤسسات موثوقة",
      color: "bg-purple-500"
    },
    {
      icon: <Clock className="h-8 w-8" />,
      title: "مرونة في المواعيد",
      description: "احجز الجلسات في الأوقات التي تناسبك مع إمكانية الإلغاء والتعديل بسهولة",
      color: "bg-orange-500"
    },
    {
      icon: <BookOpen className="h-8 w-8" />,
      title: "منهج تعليمي متدرج",
      description: "برامج تعليمية مصممة خصيصاً لجميع المستويات من المبتدئين إلى المتقدمين",
      color: "bg-red-500"
    },
    {
      icon: <Award className="h-8 w-8" />,
      title: "شهادات إتمام معتمدة",
      description: "احصل على شهادات معتمدة عند إتمام المستويات المختلفة في رحلة تعلم القرآن الكريم",
      color: "bg-indigo-500"
    }
  ]

  return (
    <section className="py-20 bg-background">
      <div className="max-w-7xl mx-auto px-4">
        {/* العنوان */}
        <div className="text-center mb-16">
          <h2 className="text-4xl font-bold text-primary font-arabic mb-4">
            لماذا تختار حلقة؟
          </h2>
          <p className="text-xl text-muted-foreground font-arabic max-w-2xl mx-auto">
            نوفر لك تجربة تعليمية متميزة مع أحدث التقنيات وأفضل المعلمين
          </p>
        </div>

        {/* شبكة الميزات */}
        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-8">
          {features.map((feature, index) => (
            <Card key={index} className="teacher-card border-0 shadow-lg">
              <CardContent className="p-8 text-center">
                {/* الأيقونة */}
                <div className={`${feature.color} w-16 h-16 rounded-full flex items-center justify-center text-white mx-auto mb-6`}>
                  {feature.icon}
                </div>
                
                {/* العنوان */}
                <h3 className="text-xl font-bold font-arabic mb-4 leading-relaxed">
                  {feature.title}
                </h3>
                
                {/* الوصف */}
                <p className="text-muted-foreground font-arabic leading-relaxed">
                  {feature.description}
                </p>
              </CardContent>
            </Card>
          ))}
        </div>

        {/* قسم الإحصائيات */}
        <div className="mt-20 bg-primary rounded-2xl p-12 text-center">
          <h3 className="text-3xl font-bold text-white font-arabic mb-8">
            أرقام تتحدث عن نفسها
          </h3>
          
          <div className="grid grid-cols-2 md:grid-cols-4 gap-8">
            <div>
              <div className="text-4xl font-bold text-white mb-2">500+</div>
              <div className="text-primary-foreground/80 font-arabic">معلم مؤهل</div>
            </div>
            <div>
              <div className="text-4xl font-bold text-white mb-2">10,000+</div>
              <div className="text-primary-foreground/80 font-arabic">طالب نشط</div>
            </div>
            <div>
              <div className="text-4xl font-bold text-white mb-2">50,000+</div>
              <div className="text-primary-foreground/80 font-arabic">حلقة مكتملة</div>
            </div>
            <div>
              <div className="text-4xl font-bold text-white mb-2">4.9/5</div>
              <div className="text-primary-foreground/80 font-arabic">تقييم المستخدمين</div>
            </div>
          </div>
        </div>
      </div>
    </section>
  )
}

export default Features

