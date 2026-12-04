import { useState } from 'react'
import type { FormEvent } from 'react'
import { ArrowRight, LoaderCircle, Check } from 'lucide-react'
import axios from 'axios'

import {
  sampleItinerary,
  SAMPLE_BUDGET,
} from '../../data/sampleItinerary'

import type { TripRequest } from '../../types/trip'
import type { AITripResponse } from '../../types/itinerary'

import { generateAITrip } from '../../services/aiService'
import AIItinerary from './AIItinerary'

const availableInterests = [
  'Culture',
  'Food',
  'Nature',
  'Adventure',
  'Shopping',
  'Relaxation',
  'History',
  'Architecture',
]

const initialTrip: TripRequest = {
  destination: '',
  departureCity: '',
  startDate: '',
  endDate: '',
  budget: 2500,
  travelers: 1,
  interests: [],
}

const inputStyle =
  'mt-2 w-full rounded-md border border-zinc-200 bg-[#f7f7fa] px-4 py-3 text-sm text-zinc-900 placeholder:text-zinc-500 outline-none focus:border-violet-500'

function localDate(date: Date) {
  const year = date.getFullYear()
  const month = String(date.getMonth() + 1).padStart(2, '0')
  const day = String(date.getDate()).padStart(2, '0')

  return `${year}-${month}-${day}`
}

export default function TripForm() {
  const [trip, setTrip] = useState<TripRequest>(initialTrip)
  const [submitted, setSubmitted] =
    useState<AITripResponse | null>(null)

  const [submittedBudget, setSubmittedBudget] = useState(0)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const today = localDate(new Date())

  function updateField<K extends keyof TripRequest>(
    field: K,
    value: TripRequest[K],
  ) {
    setTrip((previous) => ({
      ...previous,
      [field]: value,
    }))

    setSubmitted(null)
    setError(null)
  }

  function toggleInterest(interest: string) {
    setTrip((previous) => ({
      ...previous,
      interests: previous.interests.includes(interest)
        ? previous.interests.filter(
            (item) => item !== interest,
          )
        : [...previous.interests, interest],
    }))

    setSubmitted(null)
    setError(null)
  }

  function showSampleItinerary() {
    setError(null)
    setSubmittedBudget(SAMPLE_BUDGET)
    setSubmitted(sampleItinerary)
  }

  async function handleSubmit(
    event: FormEvent<HTMLFormElement>,
  ) {
    event.preventDefault()

    if (loading) return

    const duration =
      (Date.parse(trip.endDate) -
        Date.parse(trip.startDate)) /
        86400000 +
      1

    if (!Number.isFinite(duration) || duration < 1 || duration > 7) {
      setError('Please select a trip between 1 and 7 days.')
      return
    }

    setLoading(true)
    setError(null)
    setSubmitted(null)

    try {
      const result = await generateAITrip(trip)

      setSubmittedBudget(trip.budget)
      setSubmitted(result)
    } catch (err) {
      if (axios.isAxiosError(err)) {
        const detail = err.response?.data?.detail

        if (typeof detail === 'string') {
          setError(detail)
        } else if (err.code === 'ECONNABORTED') {
          setError(
            'Generation took too long. Please try again.',
          )
        } else if (err.response?.status === 422) {
          setError(
            'Please check your dates, budget and travel preferences.',
          )
        } else if (!err.response) {
          setError(
            'Unable to connect to the server.',
          )
        } else {
          setError(
            'Unable to generate your itinerary. Please try again.',
          )
        }
      } else {
        setError('An unexpected error occurred.')
      }
    } finally {
      setLoading(false)
    }
  }

  return (
    <section
      id="planner"
      className="mx-auto max-w-6xl scroll-mt-24 px-6 py-16"
    >
      <div className="mb-8">
        <p className="mb-2 text-xs font-medium uppercase tracking-widest text-violet-700">
          Trip planner
        </p>

        <h2 className="text-3xl font-semibold tracking-tight">
          Create a new trip
        </h2>

        <p className="mt-2 text-sm text-zinc-600">
          Enter your travel details to get started.
        </p>

        <div className="mt-4 flex flex-wrap items-center gap-3">
          <button
            type="button"
            disabled={loading}
            onClick={showSampleItinerary}
            className="flex items-center gap-2 rounded-md border border-violet-200 bg-violet-50 px-4 py-2 text-sm font-medium text-violet-700 transition-colors hover:bg-violet-100 disabled:opacity-60"
          >
            View sample itinerary
            <ArrowRight size={15} />
          </button>

          <span className="text-xs text-zinc-500">
            No account required
          </span>
        </div>
      </div>

      <div className="rounded-lg border border-zinc-200 bg-white p-6 md:p-8">
        <form onSubmit={handleSubmit}>
          <fieldset
            disabled={loading}
            className="space-y-7 disabled:opacity-60"
          >
            <div className="grid gap-6 md:grid-cols-2">
              <label className="text-sm font-medium text-zinc-800">
                Departure city

                <input
                  required
                  minLength={2}
                  maxLength={100}
                  className={inputStyle}
                  placeholder="Ottawa, Canada"
                  value={trip.departureCity}
                  onChange={(e) =>
                    updateField('departureCity', e.target.value)
                  }
                />
              </label>

              <label className="text-sm font-medium text-zinc-800">
                Destination

                <input
                  required
                  minLength={2}
                  maxLength={100}
                  className={inputStyle}
                  placeholder="Paris, France"
                  value={trip.destination}
                  onChange={(e) =>
                    updateField('destination', e.target.value)
                  }
                />
              </label>

              <label className="text-sm font-medium text-zinc-800">
                Start date

                <input
                  required
                  type="date"
                  min={today}
                  className={inputStyle}
                  value={trip.startDate}
                  onChange={(e) => {
                    updateField('startDate', e.target.value)

                    if (trip.endDate < e.target.value) {
                      updateField('endDate', '')
                    }
                  }}
                />
              </label>

              <label className="text-sm font-medium text-zinc-800">
                End date

                <input
                  required
                  type="date"
                  min={trip.startDate || today}
                  className={inputStyle}
                  value={trip.endDate}
                  onChange={(e) =>
                    updateField('endDate', e.target.value)
                  }
                />
              </label>

              <label className="text-sm font-medium text-zinc-800">
                Total budget (CAD)

                <input
                  required
                  type="number"
                  min={1}
                  max={1000000}
                  step="0.01"
                  className={inputStyle}
                  value={trip.budget}
                  onChange={(e) =>
                    updateField('budget', Number(e.target.value))
                  }
                />
              </label>

              <label className="text-sm font-medium text-zinc-800">
                Travelers

                <input
                  required
                  type="number"
                  min={1}
                  max={20}
                  className={inputStyle}
                  value={trip.travelers}
                  onChange={(e) =>
                    updateField('travelers', Number(e.target.value))
                  }
                />
              </label>
            </div>

            <div className="border-t border-zinc-200 pt-6">
              <fieldset>
                <legend className="mb-3 text-sm font-medium text-zinc-800">
                  Travel interests
                </legend>

                <div className="flex flex-wrap gap-2">
                  {availableInterests.map((interest) => {
                    const selected =
                      trip.interests.includes(interest)

                    return (
                      <button
                        key={interest}
                        type="button"
                        aria-pressed={selected}
                        onClick={() => toggleInterest(interest)}
                        className={`flex items-center gap-2 rounded-md border px-4 py-2 text-sm ${
                          selected
                            ? 'border-violet-400 bg-violet-100 text-violet-800'
                            : 'border-zinc-200 bg-zinc-100 text-zinc-700 hover:border-zinc-400'
                        }`}
                      >
                        {selected && <Check size={14} />}
                        {interest}
                      </button>
                    )
                  })}
                </div>
              </fieldset>
            </div>

            <div className="flex flex-wrap items-center justify-between gap-4 border-t border-zinc-200 pt-6">
              <p className="text-xs text-zinc-600">
                Maximum trip duration: 7 days
              </p>

              <button
                type="submit"
                disabled={loading}
                className="flex items-center justify-center gap-3 rounded-md bg-violet-600 px-6 py-3 text-sm font-medium text-white hover:bg-violet-500 disabled:opacity-60"
              >
                {loading ? (
                  <>
                    <LoaderCircle
                      size={17}
                      className="animate-spin"
                    />
                    Creating itinerary...
                  </>
                ) : (
                  <>
                    Create itinerary
                    <ArrowRight size={17} />
                  </>
                )}
              </button>
            </div>
          </fieldset>
        </form>

        {loading && (
          <p
            role="status"
            className="mt-5 text-sm text-zinc-700"
          >
            Researching your destination and preparing
            your travel plan. This may take a minute.
          </p>
        )}

        {error && (
          <div
            role="alert"
            className="mt-6 rounded-md border border-red-200 bg-red-50 p-4 text-sm text-red-700"
          >
            {error}
          </div>
        )}
      </div>

      {submitted && (
        <>
          {submitted.status === 'sample' && (
            <div className="mt-8 rounded-md border border-violet-200 bg-violet-50 p-4 text-sm text-violet-800">
              <p className="font-medium">
                Sample itinerary
              </p>

              <p className="mt-1">
                This is a static example of TripPlanner's output.
                Create an itinerary to run the live AI workflow.
              </p>
            </div>
          )}

          <AIItinerary
            result={submitted}
            budget={submittedBudget}
          />
        </>
      )}
    </section>
  )
}
