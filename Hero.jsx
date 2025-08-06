import { Button } from '@/components/ui/button'
import { Play, Users, BookOpen, Star } from 'lucide-react'

const Hero = () => {
  return (
    <section className="islamic-pattern min-h-screen flex items-center justify-center pt-20">
      <div className="max-w-7xl mx-auto px-4 py-20">
        <div className="grid lg:grid-cols-2 gap-12 items-center">
          {/* النص الرئيسي */}
          <div className="text-center lg:text-right rtl space-y-8 fade-in">
            <h1 className="text-5xl lg:text-6xl font-bold text-primary font-arabic leading-tight">
              تعلم القرآن الكريم
              <br />
              <span className="text-secondary">عن بُعد</span>
            </h1>
            
            <p className="text-xl text-muted-foreground font-arabic leading-relaxed max-w-2xl">
              انضم إلى آلاف الطلاب حول العالم في رحلة تعلم القرآن الكريم مع أفضل المعلمين المؤهلين. 
              جلسات صوتية تفاعلية، جماعية وفردية، في بيئة تعليمية آمنة ومحفزة.
            </p>

            {/* الإحصائيات السريعة */}
            <div className="grid grid-cols-3 gap-6 py-8">
              <div className="text-center">
                <div className="stat-number font-arabic">500+</div>
                <div className="stat-label font-arabic">معلم مؤهل</div>
              </div>
              <div className="text-center">
                <div className="stat-number font-arabic">10,000+</div>
                <div className="stat-label font-arabic">طالب نشط</div>
              </div>
              <div className="text-center">
                <div className="stat-number font-arabic">50,000+</div>
                <div className="stat-label font-arabic">حلقة مكتملة</div>
              </div>
            </div>

            {/* أزرار الدعوة للعمل */}
            <div className="flex flex-col sm:flex-row gap-4 justify-center lg:justify-start">
              <Button size="lg" className="btn-primary text-lg px-8 py-4 font-arabic">
                <BookOpen className="ml-2 h-5 w-5" />
                ابدأ التعلم الآن
              </Button>
              
              <Button size="lg" variant="outline" className="text-lg px-8 py-4 font-arabic">
                <Play className="ml-2 h-5 w-5" />
                شاهد كيف يعمل
              </Button>
            </div>

            {/* شارات الثقة */}
            <div className="flex items-center justify-center lg:justify-start space-x-6 rtl:space-x-reverse pt-8">
              <div className="flex items-center space-x-2 rtl:space-x-reverse">
                <div className="flex">
                  {[...Array(5)].map((_, i) => (
                    <Star key={i} className="h-5 w-5 fill-yellow-400 text-yellow-400" />
                  ))}
                </div>
                <span className="text-sm text-muted-foreground font-arabic">تقييم 4.9 من 5</span>
              </div>
              
              <div className="flex items-center space-x-2 rtl:space-x-reverse">
                <Users className="h-5 w-5 text-primary" />
                <span className="text-sm text-muted-foreground font-arabic">أكثر من 10,000 طالب</span>
              </div>
            </div>
          </div>

          {/* الصورة التوضيحية */}
          <div className="relative">
            <div className="relative z-10">
              <img 
                src="/src/assets/images/learning_illustration.png" 
                alt="تعلم القرآن عن بعد" 
                className="w-full h-auto rounded-2xl shadow-2xl hover-scale"
              />
            </div>
            
            {/* عناصر ديكورية */}
            <div className="absolute -top-4 -right-4 w-24 h-24 bg-primary/10 rounded-full blur-xl"></div>
            <div className="absolute -bottom-4 -left-4 w-32 h-32 bg-secondary/10 rounded-full blur-xl"></div>
          </div>
        </div>

        {/* مؤشر التمرير */}
        <div className="text-center mt-16">
          <div className="inline-flex flex-col items-center space-y-2 text-muted-foreground">
            <span className="text-sm font-arabic">اكتشف المزيد</span>
            <div className="w-6 h-10 border-2 border-muted-foreground rounded-full flex justify-center">
              <div className="w-1 h-3 bg-muted-foreground rounded-full mt-2 animate-bounce"></div>
            </div>
          </div>
        </div>
      </div>
    </section>
  )
}

export default Hero

