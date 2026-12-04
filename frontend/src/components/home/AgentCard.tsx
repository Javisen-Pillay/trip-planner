import type { LucideIcon } from 'lucide-react'

interface AgentCardProps {
  name: string
  description: string
  icon: LucideIcon
}

export default function AgentCard({
  name,
  description,
  icon: Icon,
}: AgentCardProps) {
  return (
    <article className="rounded-lg border border-zinc-200 bg-white p-6 hover:border-violet-300">
      <Icon
        size={23}
        strokeWidth={1.5}
        className="mb-5 text-violet-700"
      />

      <h3 className="text-base font-medium text-zinc-900">
        {name}
      </h3>

      <p className="mt-3 text-sm leading-relaxed text-zinc-600">
        {description}
      </p>
    </article>
  )
}
