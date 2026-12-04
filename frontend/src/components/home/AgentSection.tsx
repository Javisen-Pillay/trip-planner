import {
  Search,
  CalendarDays,
  ShieldCheck,
  Calculator,
} from 'lucide-react'

import AgentCard from './AgentCard'

const agents = [
  {
    name: '01 / Research',
    description:
      'Collects destination information using external APIs, RAG and semantic search.',
    icon: Search,
  },
  {
    name: '02 / Planning',
    description:
      'Creates a personalized itinerary with activities, schedules and estimated expenses.',
    icon: CalendarDays,
  },
  {
    name: '03 / Validation',
    description:
      'Checks itinerary structure, recalculates costs and identifies budget inconsistencies.',
    icon: ShieldCheck,
  },
  {
    name: '04 / Budget analysis',
    description:
      'Uses an MCP tool to calculate expenses, remaining budget and cost per traveler.',
    icon: Calculator,
  },
]

export default function AgentSection() {
  return (
    <section
      id="agents"
      className="scroll-mt-24 border-t border-zinc-200 py-16"
    >
      <div className="mx-auto max-w-6xl px-6">
        <p className="mb-3 text-xs font-medium uppercase tracking-widest text-violet-700">
          Under the hood
        </p>

        <h2 className="text-3xl font-semibold tracking-tight">
          How it works
        </h2>

        <p className="mt-3 max-w-xl text-sm leading-relaxed text-zinc-700">
          A four-stage workflow turns your travel preferences
          into a structured itinerary.
        </p>

        <div className="mt-8 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
          {agents.map((agent) => (
            <AgentCard key={agent.name} {...agent} />
          ))}
        </div>

        <div className="mt-6 flex flex-wrap gap-x-6 gap-y-2 text-xs text-zinc-600">
          <span>Python</span>
          <span>FastAPI</span>
          <span>LangChain</span>
          <span>LangGraph</span>
          <span>Groq</span>
          <span>PostgreSQL</span>
          <span>Qdrant</span>
          <span>Hugging Face</span>
          <span>RAG</span>
          <span>MCP</span>
        </div>
      </div>
    </section>
  )
}
