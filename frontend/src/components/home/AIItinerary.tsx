import DestinationInfo from './DestinationInfo'
import BudgetAnalysis from './BudgetAnalysis'
import KnowledgeSources from './KnowledgeSources'

import {
  MapPin,
  Clock,
  CheckCircle2,
  AlertCircle,
} from 'lucide-react'

import type {
  AITripResponse,
  BudgetAnalysis as BudgetAnalysisData,
} from '../../types/itinerary'

interface Props {
  result: AITripResponse
  budget: number
}

function money(amount: number) {
  return new Intl.NumberFormat('en-CA', {
    style: 'currency',
    currency: 'CAD',
    maximumFractionDigits: 2,
  }).format(amount)
}

function isBudgetAnalysis(
  analysis: unknown,
): analysis is BudgetAnalysisData {
  if (!analysis || typeof analysis !== 'object') {
    return false
  }

  const data = analysis as Partial<BudgetAnalysisData>

  return (
    typeof data.currency === 'string' &&
    typeof data.total_budget === 'number' &&
    typeof data.total_cost === 'number' &&
    typeof data.remaining_budget === 'number' &&
    typeof data.budget_utilization === 'number' &&
    typeof data.within_budget === 'boolean' &&
    typeof data.cost_per_traveler === 'number' &&
    typeof data.daily_cost_per_traveler === 'number' &&
    typeof data.prices_verified === 'boolean' &&
    Array.isArray(data.warnings) &&
    data.warnings.every(
      (warning) => typeof warning === 'string',
    )
  )
}

export default function AIItinerary({
  result,
  budget,
}: Props) {
  const {
    itinerary,
    warnings,
    completed_agents,
  } = result

  const activityCost = itinerary.days.reduce(
    (total, day) => total + day.estimated_cost,
    0,
  )

  const remaining =
    budget - itinerary.total_estimated_cost

  const costs = [
    {
      label: 'Accommodation',
      amount: itinerary.accommodation_estimate,
    },
    {
      label: 'Transportation',
      amount: itinerary.transportation_estimate,
    },
    {
      label: 'Food',
      amount: itinerary.food_estimate,
    },
    {
      label: 'Activities',
      amount: activityCost,
    },
  ]

  return (
    <section
      id="itinerary"
      className="mt-16 space-y-8"
    >
      {/* Itinerary header */}
      <div className="flex flex-wrap items-start justify-between gap-6">
        <div>
          <p className="mb-3 text-xs font-medium uppercase tracking-widest text-violet-700">
            Your itinerary
          </p>

          <h2 className="text-4xl font-semibold tracking-tight">
            {itinerary.destination}
          </h2>

          <p className="mt-3 text-sm text-zinc-600">
            {itinerary.duration} days
          </p>

          <p className="mt-4 max-w-2xl text-sm leading-relaxed text-zinc-700">
            {itinerary.summary}
          </p>
        </div>

        <div>
          <p className="text-xs text-zinc-600">
            Estimated total
          </p>

          <p className="mt-1 text-3xl font-semibold text-violet-700">
            {money(itinerary.total_estimated_cost)}
          </p>

          <p className="mt-1 text-xs text-zinc-600">
            CAD
          </p>
        </div>
      </div>

      {/* Destination information */}
      {result.travel_data && (
        <DestinationInfo data={result.travel_data} />
      )}

      {/* Budget overview */}
      <div className="overflow-hidden rounded-lg border border-zinc-200 bg-white">
        <div className="border-b border-zinc-200 px-6 py-4">
          <h3 className="text-sm font-medium">
            Budget overview
          </h3>
        </div>

        <div className="grid grid-cols-2 lg:grid-cols-4">
          {costs.map((cost) => (
            <div
              key={cost.label}
              className="border-b border-r border-zinc-200 p-6"
            >
              <p className="text-xs text-zinc-600">
                {cost.label}
              </p>

              <p className="mt-2 text-xl font-medium">
                {money(cost.amount)}
              </p>
            </div>
          ))}
        </div>

        <div className="flex flex-wrap items-center justify-between gap-3 p-6">
          <div>
            <p className="text-sm text-zinc-700">
              {remaining >= 0
                ? 'Remaining budget'
                : 'Over budget'}
            </p>

            <p
              className={`mt-1 text-xl font-semibold ${
                remaining >= 0
                  ? 'text-violet-700'
                  : 'text-red-700'
              }`}
            >
              {money(Math.abs(remaining))}
            </p>
          </div>

          <p className="text-xs text-zinc-600">
            Prices are unverified estimates.
          </p>
        </div>
      </div>

      {/* MCP budget analysis */}
      {isBudgetAnalysis(result.budget_analysis) && (
        <BudgetAnalysis
          analysis={result.budget_analysis}
        />
      )}

      {/* Itinerary timeline */}
      <div>
        <h3 className="mb-6 text-xl font-semibold">
          Daily schedule
        </h3>

        <div className="space-y-5">
          {itinerary.days.map((day) => (
            <article
              key={day.day}
              className="rounded-lg border border-zinc-200 bg-white"
            >
              <div className="flex flex-wrap items-center justify-between gap-4 border-b border-zinc-200 p-6">
                <div>
                  <p className="mb-2 text-xs font-medium tracking-widest text-violet-700">
                    DAY {String(day.day).padStart(2, '0')}
                  </p>

                  <h4 className="text-lg font-medium">
                    {day.title}
                  </h4>
                </div>

                <p className="text-sm text-zinc-700">
                  {money(day.estimated_cost)}
                </p>
              </div>

              <div className="p-6">
                {day.activities.map((activity, index) => (
                  <div
                    key={`${day.day}-${index}`}
                    className="relative ml-2 border-l border-zinc-200 pb-8 pl-6 last:pb-0"
                  >
                    <span className="absolute -left-[5px] top-1.5 h-2.5 w-2.5 rounded-full bg-violet-500" />

                    <div className="mb-2 flex items-center gap-2 text-xs text-violet-700">
                      <Clock size={13} />
                      {activity.time}
                    </div>

                    <div className="flex justify-between gap-4">
                      <h5 className="text-sm font-medium text-zinc-900">
                        {activity.name}
                      </h5>

                      <span className="shrink-0 text-sm text-zinc-700">
                        {money(activity.estimated_cost)}
                      </span>
                    </div>

                    <p className="mt-2 text-sm leading-relaxed text-zinc-700">
                      {activity.description}
                    </p>

                    <p className="mt-3 flex items-center gap-2 text-xs text-zinc-600">
                      <MapPin size={13} />
                      {activity.location}
                    </p>
                  </div>
                ))}
              </div>
            </article>
          ))}
        </div>
      </div>

      {/* Travel tips */}
      <div className="rounded-lg border border-zinc-200 bg-white p-6">
        <h3 className="mb-5 text-lg font-medium">
          Before you go
        </h3>

        <ul className="space-y-4">
          {itinerary.travel_tips.map((tip, index) => (
            <li
              key={index}
              className="flex gap-3 text-sm leading-relaxed text-zinc-700"
            >
              <span className="text-xs text-violet-700">
                {String(index + 1).padStart(2, '0')}
              </span>

              {tip}
            </li>
          ))}
        </ul>
      </div>

      {/* Validation warnings */}
      {warnings.length > 0 && (
        <div className="rounded-lg border border-amber-200 bg-amber-50 p-6">
          <h3 className="mb-3 flex items-center gap-2 text-sm font-medium text-amber-800">
            <AlertCircle size={17} />
            Planning notes
          </h3>

          {warnings.map((warning, index) => (
            <p
              key={index}
              className="mt-2 text-sm text-amber-800"
            >
              {warning}
            </p>
          ))}
        </div>
      )}

      {/* RAG knowledge sources */}
      <KnowledgeSources
        documents={result.retrieved_documents ?? []}
      />

      {/* Technical details */}
      <details className="rounded-lg border border-zinc-200 bg-white p-5">
        <summary className="cursor-pointer text-sm text-zinc-700">
          Generation details
        </summary>

        <div className="mt-5 space-y-3">
          {completed_agents.map((agent) => (
            <div
              key={agent}
              className="flex items-center gap-2 text-sm capitalize text-zinc-700"
            >
              <CheckCircle2
                size={15}
                className="text-violet-700"
              />

              {agent === 'budget_mcp'
                ? 'Budget analysis (MCP)'
                : agent}
            </div>
          ))}
        </div>

        <p className="mt-5 border-t border-zinc-200 pt-4 text-xs text-zinc-600">
          Groq · GPT-OSS · LangChain · LangGraph · Qdrant ·
          Hugging Face · MCP
        </p>
      </details>
    </section>
  )
}
