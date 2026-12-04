import {
  MapPin,
  CalendarDays,
  Wallet,
  Users,
  CheckCircle,
} from 'lucide-react'

import type { TripResponse } from '../../types/trip'

interface TripSummaryProps {
  trip: TripResponse
}

function formatCurrency(amount: number) {
  return new Intl.NumberFormat('en-CA', {
    style: 'currency',
    currency: 'CAD',
  }).format(amount)
}

export default function TripSummary({
  trip,
}: TripSummaryProps) {
  const statistics = [
    {
      label: 'Duration',
      value: `${trip.duration} days`,
      icon: CalendarDays,
    },
    {
      label: 'Total budget',
      value: formatCurrency(trip.totalBudget),
      icon: Wallet,
    },
    {
      label: 'Daily budget',
      value: formatCurrency(trip.dailyBudget),
      icon: Wallet,
    },
    {
      label: 'Travelers',
      value: trip.travelers,
      icon: Users,
    },
  ]

  return (
    <section
      role="status"
      className="mt-8 rounded-2xl border border-emerald-200 bg-emerald-50 p-6"
    >
      <div className="flex items-center gap-2 font-semibold text-emerald-700">
        <CheckCircle size={22} />
        Travel request processed
      </div>

      <h3 className="mt-4 flex items-center gap-2 text-2xl font-bold text-slate-900">
        <MapPin size={24} />
        {trip.destination}
      </h3>

      <p className="mt-2 text-slate-500">
        Departing from {trip.departureCity}
      </p>

      <div className="mt-6 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        {statistics.map(({ label, value, icon: Icon }) => (
          <div key={label} className="rounded-xl bg-white p-4">
            <Icon className="mb-2 text-emerald-700" />

            <p className="text-sm text-slate-500">
              {label}
            </p>

            <p className="text-xl font-bold">
              {value}
            </p>
          </div>
        ))}
      </div>

      <div className="mt-6 flex flex-wrap gap-2">
        {trip.interests.map((interest) => (
          <span
            key={interest}
            className="rounded-full bg-emerald-100 px-3 py-1 text-sm text-emerald-800"
          >
            {interest}
          </span>
        ))}
      </div>

      <p className="mt-6 text-sm text-slate-500">
        {trip.message}
      </p>
    </section>
  )
}