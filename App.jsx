import './App.css'
import Navbar from './components/Navbar'
import Hero from './components/Hero'
import ActiveSessions from './components/ActiveSessions'
import FeaturedTeachers from './components/FeaturedTeachers'
import Features from './components/Features'
import Footer from './components/Footer'

function App() {
  return (
    <div className="rtl min-h-screen">
      <Navbar />
      <Hero />
      <ActiveSessions />
      <FeaturedTeachers />
      <Features />
      <Footer />
    </div>
  )
}

export default App
