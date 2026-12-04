import { Compass } from 'lucide-react'

export default function Footer() {
  return (
    <footer className="border-t border-zinc-200">
      <div className="mx-auto flex max-w-6xl flex-wrap items-center justify-between gap-4 px-6 py-8">
        <div className="flex items-center gap-2">
          <Compass
            size={19}
            className="text-violet-700"
          />

          <span className="text-sm font-medium">
            TripPlanner
          </span>
        </div>

        <p className="text-xs text-zinc-600">
          An AI travel planning project.
        </p>

        <p className="text-xs text-zinc-500">
          © {new Date().getFullYear()} TripPlanner
        </p>
      </div>
    </footer>
  )
}
