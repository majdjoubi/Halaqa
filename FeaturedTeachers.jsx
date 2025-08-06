import { Button } from '@/components/ui/button'
import { Card, CardContent } from '@/components/ui/card'
import { Badge } from '@/components/ui/badge'
import { Star, MapPin, Calendar, Users } from 'lucide-react'

const FeaturedTeachers = () => {
  const teachers = [
    {
      id: 1,
      name: "الشيخ أحمد محمد",
      image: "/src/assets/images/teacher_example1.png",
      country: "مصر",
      specialization: "تحفيظ وتجويد",
      rating: 4.9,
      totalStudents: 1250,
      totalSessions: 3400,
      experience: "15 سنة",
      certificates: ["إجازة في القراءات العشر", "دكتوراه في علوم القرآن"],
      nextSession: "اليوم 19:30",
      hourlyRate: 25,
      languages: ["العربية", "الإنجليزية"]
    },
    {
      id: 2,
      name: "الأستاذة فاطمة أحمد",
      image: "/src/assets/images/teacher_example2.png",
      country: "السعودية",
      specialization: "تجويد للنساء",
      rating: 4.8,
      totalStudents: 890,
      totalSessions: 2100,
      experience: "12 سنة",
      certificates: ["إجازة في رواية حفص", "ماجستير في التجويد"],
      nextSession: "غداً 20:00",
      hourlyRate: 30,
      languages: ["العربية"]
    },
    {
      id: 3,
      name: "الشيخ محمد علي",
      image: "/src/assets/images/teacher_example1.png",
      country: "الأردن",
      specialization: "تحفيظ للأطفال",
      rating: 4.7,
      totalStudents: 650,
      totalSessions: 1800,
      experience: "10 سنوات",
      certificates: ["إجازة في التحفيظ", "دبلوم في التربية الإسلامية"],
      nextSession: "الأحد 18:00",
      hourlyRate: 20,
      languages: ["العربية", "الفرنسية"]
    }
  ]

  return (
    <section className="py-20 bg-muted/30" id="teachers">
      <div className="max-w-7xl mx-auto px-4">
        {/* العنوان */}
        <div className="text-center mb-16">
          <h2 className="text-4xl font-bold text-primary font-arabic mb-4">
            المعلمون المميزون
          </h2>
          <p className="text-xl text-muted-foreground font-arabic max-w-2xl mx-auto">
            تعلم مع نخبة من أفضل معلمي القرآن الكريم المؤهلين والمعتمدين
          </p>
        </div>

        {/* شبكة المعلمين */}
        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-8">
          {teachers.map((teacher) => (
            <Card key={teacher.id} className="teacher-card overflow-hidden">
              <CardContent className="p-6">
                {/* صورة المعلم ومعلومات أساسية */}
                <div className="text-center mb-6">
                  <div className="relative inline-block">
                    <img 
                      src={teacher.image} 
                      alt={teacher.name}
                      className="w-24 h-24 rounded-full object-cover mx-auto mb-4 border-4 border-primary/20"
                    />
                    <div className="absolute -bottom-1 -right-1 w-6 h-6 bg-green-500 rounded-full border-2 border-white"></div>
                  </div>
                  
                  <h3 className="text-xl font-bold font-arabic mb-2">{teacher.name}</h3>
                  
                  <div className="flex items-center justify-center space-x-2 rtl:space-x-reverse mb-2">
                    <MapPin className="h-4 w-4 text-muted-foreground" />
                    <span className="text-muted-foreground font-arabic">{teacher.country}</span>
                  </div>
                  
                  <Badge variant="secondary" className="font-arabic">
                    {teacher.specialization}
                  </Badge>
                </div>

                {/* التقييم والإحصائيات */}
                <div className="space-y-4 mb-6">
                  <div className="flex items-center justify-between">
                    <div className="flex items-center space-x-1 rtl:space-x-reverse">
                      <Star className="h-4 w-4 fill-yellow-400 text-yellow-400" />
                      <span className="font-bold">{teacher.rating}</span>
                      <span className="text-sm text-muted-foreground font-arabic">({teacher.totalSessions} جلسة)</span>
                    </div>
                    <div className="text-sm text-muted-foreground font-arabic">
                      {teacher.experience}
                    </div>
                  </div>

                  <div className="grid grid-cols-2 gap-4 text-center">
                    <div>
                      <div className="text-lg font-bold text-primary">{teacher.totalStudents}</div>
                      <div className="text-xs text-muted-foreground font-arabic">طالب</div>
                    </div>
                    <div>
                      <div className="text-lg font-bold text-primary">${teacher.hourlyRate}</div>
                      <div className="text-xs text-muted-foreground font-arabic">للساعة</div>
                    </div>
                  </div>
                </div>

                {/* الجلسة القادمة */}
                <div className="bg-muted/50 rounded-lg p-3 mb-4">
                  <div className="flex items-center space-x-2 rtl:space-x-reverse">
                    <Calendar className="h-4 w-4 text-primary" />
                    <span className="text-sm font-arabic">الجلسة القادمة:</span>
                  </div>
                  <div className="text-sm font-medium font-arabic mt-1">{teacher.nextSession}</div>
                </div>

                {/* اللغات */}
                <div className="flex flex-wrap gap-2 mb-4">
                  {teacher.languages.map((lang, index) => (
                    <Badge key={index} variant="outline" className="text-xs font-arabic">
                      {lang}
                    </Badge>
                  ))}
                </div>

                {/* أزرار الإجراء */}
                <div className="space-y-2">
                  <Button className="w-full font-arabic">
                    <Users className="h-4 w-4 ml-2" />
                    انضم للحلقة الجماعية
                  </Button>
                  <Button variant="outline" className="w-full font-arabic">
                    احجز جلسة خاصة
                  </Button>
                </div>
              </CardContent>
            </Card>
          ))}
        </div>

        {/* زر عرض المزيد */}
        <div className="text-center mt-12">
          <Button size="lg" variant="outline" className="font-arabic">
            عرض جميع المعلمين
          </Button>
        </div>
      </div>
    </section>
  )
}

export default FeaturedTeachers

