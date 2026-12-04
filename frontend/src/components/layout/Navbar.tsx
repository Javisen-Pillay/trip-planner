import { Compass, ArrowUpRight } from 'lucide-react'

export default function Navbar() {
  return (
    <header className="sticky top-0 z-50 border-b border-zinc-200 bg-[#f7f7fa]">
      <nav className="mx-auto flex min-h-16 max-w-6xl flex-wrap items-center justify-between gap-4 px-6 py-3">

        <a href="#" className="flex items-center gap-2">
          <Compass size={25} className="text-violet-700" />
          <span className="text-lg font-semibold tracking-tight">
            TripPlanner
          </span>
        </a>

        <div className="flex items-center gap-5 text-sm">
          <a
            href="#planner"
            className="text-zinc-700 hover:text-zinc-900"
          >
            Planner
          </a>

          <a
            href="#agents"
            className="text-zinc-700 hover:text-zinc-900"
          >
            How it works
          </a>

          <a
            href="#planner"
            className="hidden items-center gap-2 rounded-md bg-violet-600 px-4 py-2 font-medium text-white hover:bg-violet-500 sm:flex"
          >
            New trip
            <ArrowUpRight size={15} />
          </a>
        </div>
      </nav>
    </header>
  )
}
