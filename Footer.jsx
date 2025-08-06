import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Facebook, Twitter, Instagram, Youtube, Mail, Phone, MapPin } from 'lucide-react'

const Footer = () => {
  return (
    <footer className="bg-primary text-primary-foreground">
      <div className="max-w-7xl mx-auto px-4 py-16">
        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-8">
          {/* معلومات الشركة */}
          <div className="space-y-6">
            <div className="flex items-center space-x-3 rtl:space-x-reverse">
              <img 
                src="/src/assets/logos/halqa_logo.png" 
                alt="شعار حلقة" 
                className="h-10 w-10 brightness-0 invert"
              />
              <span className="text-2xl font-bold font-arabic">حلقة</span>
            </div>
            
            <p className="text-primary-foreground/80 font-arabic leading-relaxed">
              منصة رائدة في تعليم القرآن الكريم عن بُعد، نجمع بين أفضل المعلمين المؤهلين 
              والطلاب الراغبين في التعلم من جميع أنحاء العالم.
            </p>
            
            <div className="flex space-x-4 rtl:space-x-reverse">
              <Button size="icon" variant="ghost" className="text-primary-foreground hover:bg-primary-foreground/10">
                <Facebook className="h-5 w-5" />
              </Button>
              <Button size="icon" variant="ghost" className="text-primary-foreground hover:bg-primary-foreground/10">
                <Twitter className="h-5 w-5" />
              </Button>
              <Button size="icon" variant="ghost" className="text-primary-foreground hover:bg-primary-foreground/10">
                <Instagram className="h-5 w-5" />
              </Button>
              <Button size="icon" variant="ghost" className="text-primary-foreground hover:bg-primary-foreground/10">
                <Youtube className="h-5 w-5" />
              </Button>
            </div>
          </div>

          {/* روابط سريعة */}
          <div>
            <h3 className="text-lg font-bold font-arabic mb-6">روابط سريعة</h3>
            <ul className="space-y-3">
              <li>
                <a href="#" className="text-primary-foreground/80 hover:text-primary-foreground transition-colors font-arabic">
                  الرئيسية
                </a>
              </li>
              <li>
                <a href="#teachers" className="text-primary-foreground/80 hover:text-primary-foreground transition-colors font-arabic">
                  المعلمون
                </a>
              </li>
              <li>
                <a href="#sessions" className="text-primary-foreground/80 hover:text-primary-foreground transition-colors font-arabic">
                  الحلقات
                </a>
              </li>
              <li>
                <a href="#" className="text-primary-foreground/80 hover:text-primary-foreground transition-colors font-arabic">
                  الأسعار
                </a>
              </li>
              <li>
                <a href="#" className="text-primary-foreground/80 hover:text-primary-foreground transition-colors font-arabic">
                  عن الموقع
                </a>
              </li>
              <li>
                <a href="#" className="text-primary-foreground/80 hover:text-primary-foreground transition-colors font-arabic">
                  اتصل بنا
                </a>
              </li>
            </ul>
          </div>

          {/* خدمات */}
          <div>
            <h3 className="text-lg font-bold font-arabic mb-6">خدماتنا</h3>
            <ul className="space-y-3">
              <li>
                <a href="#" className="text-primary-foreground/80 hover:text-primary-foreground transition-colors font-arabic">
                  تحفيظ القرآن
                </a>
              </li>
              <li>
                <a href="#" className="text-primary-foreground/80 hover:text-primary-foreground transition-colors font-arabic">
                  تعليم التجويد
                </a>
              </li>
              <li>
                <a href="#" className="text-primary-foreground/80 hover:text-primary-foreground transition-colors font-arabic">
                  الحلقات الجماعية
                </a>
              </li>
              <li>
                <a href="#" className="text-primary-foreground/80 hover:text-primary-foreground transition-colors font-arabic">
                  الجلسات الفردية
                </a>
              </li>
              <li>
                <a href="#" className="text-primary-foreground/80 hover:text-primary-foreground transition-colors font-arabic">
                  برامج الأطفال
                </a>
              </li>
              <li>
                <a href="#" className="text-primary-foreground/80 hover:text-primary-foreground transition-colors font-arabic">
                  الشهادات المعتمدة
                </a>
              </li>
            </ul>
          </div>

          {/* معلومات الاتصال والنشرة الإخبارية */}
          <div>
            <h3 className="text-lg font-bold font-arabic mb-6">تواصل معنا</h3>
            
            <div className="space-y-4 mb-6">
              <div className="flex items-center space-x-3 rtl:space-x-reverse">
                <Mail className="h-5 w-5 text-primary-foreground/60" />
                <span className="text-primary-foreground/80 font-arabic">info@halqa.com</span>
              </div>
              <div className="flex items-center space-x-3 rtl:space-x-reverse">
                <Phone className="h-5 w-5 text-primary-foreground/60" />
                <span className="text-primary-foreground/80 font-arabic">+966 50 123 4567</span>
              </div>
              <div className="flex items-center space-x-3 rtl:space-x-reverse">
                <MapPin className="h-5 w-5 text-primary-foreground/60" />
                <span className="text-primary-foreground/80 font-arabic">الرياض، المملكة العربية السعودية</span>
              </div>
            </div>

            <div>
              <h4 className="font-bold font-arabic mb-3">اشترك في النشرة الإخبارية</h4>
              <div className="flex space-x-2 rtl:space-x-reverse">
                <Input 
                  placeholder="بريدك الإلكتروني" 
                  className="bg-primary-foreground/10 border-primary-foreground/20 text-primary-foreground placeholder:text-primary-foreground/60"
                />
                <Button variant="secondary" className="font-arabic">
                  اشترك
                </Button>
              </div>
            </div>
          </div>
        </div>

        {/* خط الفصل */}
        <div className="border-t border-primary-foreground/20 mt-12 pt-8">
          <div className="flex flex-col md:flex-row justify-between items-center space-y-4 md:space-y-0">
            <p className="text-primary-foreground/60 font-arabic">
              © 2024 حلقة. جميع الحقوق محفوظة.
            </p>
            
            <div className="flex space-x-6 rtl:space-x-reverse">
              <a href="#" className="text-primary-foreground/60 hover:text-primary-foreground transition-colors font-arabic">
                سياسة الخصوصية
              </a>
              <a href="#" className="text-primary-foreground/60 hover:text-primary-foreground transition-colors font-arabic">
                شروط الاستخدام
              </a>
              <a href="#" className="text-primary-foreground/60 hover:text-primary-foreground transition-colors font-arabic">
                سياسة الاسترداد
              </a>
            </div>
          </div>
        </div>
      </div>
    </footer>
  )
}

export default Footer

