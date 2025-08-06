import { useState } from 'react'
import { Button } from '@/components/ui/button'
import { Bell, User, Menu, X } from 'lucide-react'

const Navbar = () => {
  const [isMenuOpen, setIsMenuOpen] = useState(false)

  return (
    <nav className="navbar fixed top-0 left-0 right-0 z-50 px-4 py-3">
      <div className="max-w-7xl mx-auto flex items-center justify-between">
        {/* الشعار */}
        <div className="flex items-center space-x-3 rtl:space-x-reverse">
          <img 
            src="/src/assets/logos/halqa_logo.png" 
            alt="شعار حلقة" 
            className="h-10 w-10"
          />
          <span className="text-2xl font-bold text-primary font-arabic">حلقة</span>
        </div>

        {/* القائمة الرئيسية - سطح المكتب */}
        <div className="hidden md:flex items-center space-x-8 rtl:space-x-reverse">
          <a href="#" className="text-foreground hover:text-primary transition-colors font-arabic">
            الرئيسية
          </a>
          <a href="#teachers" className="text-foreground hover:text-primary transition-colors font-arabic">
            المعلمون
          </a>
          <a href="#sessions" className="text-foreground hover:text-primary transition-colors font-arabic">
            الحلقات
          </a>
          <a href="#about" className="text-foreground hover:text-primary transition-colors font-arabic">
            عن الموقع
          </a>
          <a href="#contact" className="text-foreground hover:text-primary transition-colors font-arabic">
            اتصل بنا
          </a>
        </div>

        {/* أزرار المستخدم */}
        <div className="hidden md:flex items-center space-x-4 rtl:space-x-reverse">
          <Button variant="ghost" size="icon" className="relative">
            <Bell className="h-5 w-5" />
            <span className="absolute -top-1 -right-1 h-3 w-3 bg-destructive rounded-full"></span>
          </Button>
          
          <Button variant="ghost" size="icon">
            <User className="h-5 w-5" />
          </Button>
          
          <Button className="btn-primary font-arabic">
            تسجيل الدخول
          </Button>
          
          <Button variant="outline" className="font-arabic">
            إنشاء حساب
          </Button>
        </div>

        {/* زر القائمة - الهاتف المحمول */}
        <Button
          variant="ghost"
          size="icon"
          className="md:hidden"
          onClick={() => setIsMenuOpen(!isMenuOpen)}
        >
          {isMenuOpen ? <X className="h-6 w-6" /> : <Menu className="h-6 w-6" />}
        </Button>
      </div>

      {/* القائمة المنسدلة - الهاتف المحمول */}
      {isMenuOpen && (
        <div className="md:hidden mt-4 pb-4 border-t border-border">
          <div className="flex flex-col space-y-4 pt-4">
            <a href="#" className="text-foreground hover:text-primary transition-colors font-arabic px-4">
              الرئيسية
            </a>
            <a href="#teachers" className="text-foreground hover:text-primary transition-colors font-arabic px-4">
              المعلمون
            </a>
            <a href="#sessions" className="text-foreground hover:text-primary transition-colors font-arabic px-4">
              الحلقات
            </a>
            <a href="#about" className="text-foreground hover:text-primary transition-colors font-arabic px-4">
              عن الموقع
            </a>
            <a href="#contact" className="text-foreground hover:text-primary transition-colors font-arabic px-4">
              اتصل بنا
            </a>
            <div className="flex flex-col space-y-2 px-4 pt-4 border-t border-border">
              <Button className="btn-primary font-arabic w-full">
                تسجيل الدخول
              </Button>
              <Button variant="outline" className="font-arabic w-full">
                إنشاء حساب
              </Button>
            </div>
          </div>
        </div>
      )}
    </nav>
  )
}

export default Navbar

