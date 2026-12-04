import Navbar from '../components/layout/Navbar'
import Footer from '../components/layout/Footer'
import Hero from '../components/home/Hero'
import TripForm from '../components/home/TripForm'
import AgentSection from '../components/home/AgentSection'

export default function HomePage() {
  return (
    <div className="min-h-screen bg-[#f7f7fa] text-zinc-900">
      <Navbar />

      <main>
        <Hero />
        <TripForm />
        <AgentSection />
      </main>

      <Footer />
    </div>
  )
}
