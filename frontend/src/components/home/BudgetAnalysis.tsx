import { Calculator } from 'lucide-react'

import type {
  BudgetAnalysis as BudgetAnalysisData,
} from '../../types/itinerary'

interface Props {
  analysis: BudgetAnalysisData
}

const money = (amount: number) =>
  new Intl.NumberFormat('en-CA', {
    style: 'currency',
    currency: 'CAD',
  }).format(amount)

export default function BudgetAnalysis({
  analysis,
}: Props) {

  const utilization = Math.min(
    Math.max(analysis.budget_utilization, 0),
    100,
  )

  return (
    <section className="rounded-lg border border-zinc-200 bg-white p-6">

      <div className="flex items-center gap-2">
        <Calculator
          size={18}
          className="text-violet-700"
        />

        <h3 className="font-semibold text-zinc-900">
          Budget analysis
        </h3>
      </div>

      <div className="mt-5 grid grid-cols-2 gap-5">

        <div>
          <p className="text-sm text-zinc-600">
            Cost per traveler
          </p>

          <p className="mt-1 text-xl font-semibold text-zinc-900">
            {money(analysis.cost_per_traveler)}
          </p>
        </div>

        <div>
          <p className="text-sm text-zinc-600">
            Daily cost per traveler
          </p>

          <p className="mt-1 text-xl font-semibold text-zinc-900">
            {money(analysis.daily_cost_per_traveler)}
          </p>
        </div>

      </div>

      <div className="mt-6">

        <div className="flex justify-between text-sm">
          <span className="text-zinc-600">
            Budget utilization
          </span>

          <span className="font-medium text-zinc-900">
            {analysis.budget_utilization.toFixed(1)}%
          </span>
        </div>

        <div className="mt-2 h-2 overflow-hidden rounded-full bg-zinc-100">

          <div
            className={`h-full rounded-full ${
              analysis.within_budget
                ? 'bg-violet-600'
                : 'bg-red-600'
            }`}
            style={{
              width: `${utilization}%`,
            }}
          />

        </div>

      </div>

      {analysis.warnings.length > 0 && (
        <div className="mt-5 space-y-2 rounded-md bg-amber-50 p-3">

          {analysis.warnings.map((warning, index) => (
            <p
              key={index}
              className="text-sm text-amber-900"
            >
              {warning}
            </p>
          ))}

        </div>
      )}

      <p className="mt-5 text-xs text-zinc-600">
        Calculated using an MCP budget tool.
        Prices are unverified estimates.
      </p>

    </section>
  )
}
