import { Button } from '@/components/ui/button'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Badge } from '@/components/ui/badge'
import { Clock, Users, Mic, Volume2 } from 'lucide-react'

const ActiveSessions = () => {
  const activeSessions = [
    {
      id: 1,
      title: "تحفيظ سورة البقرة - الجزء الأول",
      teacher: "الشيخ أحمد محمد",
      teacherImage: "/src/assets/images/teacher_example1.png",
      participants: 24,
      maxParticipants: 30,
      startTime: "19:30",
      duration: "60 دقيقة",
      level: "مبتدئ",
      type: "جماعي",
      isLive: true
    },
    {
      id: 2,
      title: "تجويد وتلاوة - سورة الكهف",
      teacher: "الأستاذة فاطمة أحمد",
      teacherImage: "/src/assets/images/teacher_example2.png",
      participants: 18,
      maxParticipants: 25,
      startTime: "20:00",
      duration: "45 دقيقة",
      level: "متوسط",
      type: "جماعي",
      isLive: true
    },
    {
      id: 3,
      title: "مراجعة الحفظ - جزء عم",
      teacher: "الشيخ محمد علي",
      teacherImage: "/src/assets/images/teacher_example1.png",
      participants: 12,
      maxParticipants: 20,
      startTime: "21:00",
      duration: "30 دقيقة",
      level: "جميع المستويات",
      type: "جماعي",
      isLive: false
    }
  ]

  return (
    <section className="py-20 bg-background" id="sessions">
      <div className="max-w-7xl mx-auto px-4">
        {/* العنوان */}
        <div className="text-center mb-16">
          <h2 className="text-4xl font-bold text-primary font-arabic mb-4">
            الحلقات النشطة الآن
          </h2>
          <p className="text-xl text-muted-foreground font-arabic max-w-2xl mx-auto">
            انضم إلى الحلقات المباشرة أو تصفح الحلقات القادمة واحجز مكانك
          </p>
        </div>

        {/* شبكة الحلقات */}
        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-8">
          {activeSessions.map((session) => (
            <Card key={session.id} className="teacher-card overflow-hidden">
              <CardHeader className="pb-4">
                <div className="flex items-center justify-between mb-3">
                  <Badge 
                    variant={session.isLive ? "default" : "secondary"}
                    className={`${session.isLive ? 'bg-red-500 hover:bg-red-600' : ''} font-arabic`}
                  >
                    {session.isLive ? (
                      <>
                        <div className="w-2 h-2 bg-white rounded-full mr-2 animate-pulse"></div>
                        مباشر الآن
                      </>
                    ) : (
                      'قريباً'
                    )}
                  </Badge>
                  <Badge variant="outline" className="font-arabic">
                    {session.type}
                  </Badge>
                </div>
                
                <CardTitle className="text-lg font-arabic leading-relaxed">
                  {session.title}
                </CardTitle>
              </CardHeader>

              <CardContent className="space-y-4">
                {/* معلومات المعلم */}
                <div className="flex items-center space-x-3 rtl:space-x-reverse">
                  <img 
                    src={session.teacherImage} 
                    alt={session.teacher}
                    className="w-10 h-10 rounded-full object-cover"
                  />
                  <div>
                    <p className="font-medium font-arabic">{session.teacher}</p>
                    <p className="text-sm text-muted-foreground font-arabic">{session.level}</p>
                  </div>
                </div>

                {/* تفاصيل الجلسة */}
                <div className="grid grid-cols-2 gap-4 text-sm">
                  <div className="flex items-center space-x-2 rtl:space-x-reverse">
                    <Clock className="h-4 w-4 text-primary" />
                    <span className="font-arabic">{session.startTime}</span>
                  </div>
                  <div className="flex items-center space-x-2 rtl:space-x-reverse">
                    <Users className="h-4 w-4 text-primary" />
                    <span className="font-arabic">{session.participants}/{session.maxParticipants}</span>
                  </div>
                </div>

                {/* شريط التقدم للمشاركين */}
                <div className="space-y-2">
                  <div className="flex justify-between text-sm font-arabic">
                    <span>المشاركون</span>
                    <span>{Math.round((session.participants / session.maxParticipants) * 100)}%</span>
                  </div>
                  <div className="w-full bg-muted rounded-full h-2">
                    <div 
                      className="bg-primary h-2 rounded-full transition-all duration-300"
                      style={{ width: `${(session.participants / session.maxParticipants) * 100}%` }}
                    ></div>
                  </div>
                </div>

                {/* أزرار الإجراء */}
                <div className="flex space-x-2 rtl:space-x-reverse pt-4">
                  {session.isLive ? (
                    <>
                      <Button size="sm" className="flex-1 font-arabic">
                        <Volume2 className="h-4 w-4 ml-2" />
                        استمع
                      </Button>
                      <Button size="sm" variant="outline" className="flex-1 font-arabic">
                        <Mic className="h-4 w-4 ml-2" />
                        شارك
                      </Button>
                    </>
                  ) : (
                    <Button size="sm" variant="outline" className="w-full font-arabic">
                      احجز مكانك
                    </Button>
                  )}
                </div>
              </CardContent>
            </Card>
          ))}
        </div>

        {/* زر عرض المزيد */}
        <div className="text-center mt-12">
          <Button size="lg" variant="outline" className="font-arabic">
            عرض جميع الحلقات
          </Button>
        </div>
      </div>
    </section>
  )
}

export default ActiveSessions

