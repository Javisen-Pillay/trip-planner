import { ArrowRight } from 'lucide-react'

export default function Hero() {
  return (
    <section className="border-b border-zinc-200 bg-white">
      <div className="mx-auto max-w-6xl px-6 py-16 md:py-20">

        <p className="mb-4 text-xs font-medium uppercase tracking-widest text-violet-700">
          Travel planning
        </p>

        <h1 className="max-w-3xl text-5xl font-semibold tracking-tight text-zinc-900 md:text-6xl">
          Your next trip,
          <span className="block text-violet-700">
            planned around you.
          </span>
        </h1>

        <p className="mt-5 max-w-xl text-base leading-relaxed text-zinc-700">
          Create a personalized travel itinerary based on
          your destination, dates, interests and budget.
        </p>

        <a
          href="#planner"
          className="mt-7 inline-flex items-center gap-3 rounded-md bg-violet-600 px-5 py-3 text-sm font-medium text-white hover:bg-violet-700"
        >
          Start planning
          <ArrowRight size={17} />
        </a>

        <div className="mt-10 flex flex-wrap gap-x-8 gap-y-3 border-t border-zinc-200 pt-5 text-xs text-zinc-600">
          <span>Personalized itineraries</span>
          <span>Budget estimates in CAD</span>
          <span>Up to 7 days per trip</span>
        </div>

      </div>
    </section>
  )
}
