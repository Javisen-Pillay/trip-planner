import { Database } from 'lucide-react'

import type {
  RetrievedDocument,
} from '../../types/itinerary'

interface Props {
  documents: RetrievedDocument[]
}

export default function KnowledgeSources({
  documents,
}: Props) {

  if (documents.length === 0) {
    return null
  }

  return (
    <details className="rounded-lg border border-zinc-200 bg-white p-6">

      <summary className="cursor-pointer text-sm font-semibold text-zinc-900">
        <span className="inline-flex items-center gap-2">
          <Database
            size={16}
            className="text-violet-700"
          />

          Retrieved knowledge ({documents.length})
        </span>
      </summary>

      <p className="mt-4 text-sm text-zinc-600">
        Relevant documents retrieved using semantic
        search from the travel knowledge base.
      </p>

      <div className="mt-5 space-y-4">
        {documents.map((document) => (
          <div
            key={document.id}
            className="rounded-md border border-zinc-200 bg-zinc-50 p-4"
          >
            <div className="flex flex-wrap items-center justify-between gap-2">
              <h4 className="text-sm font-semibold text-zinc-900">
                {document.title}
              </h4>

              <span className="text-xs font-medium text-violet-700">
                Similarity: {document.score.toFixed(2)}
              </span>
            </div>

            <p className="mt-2 text-xs capitalize text-zinc-600">
              {document.category}
            </p>

            <p className="mt-3 text-sm leading-relaxed text-zinc-700">
              {document.content}
            </p>

            <p className="mt-3 text-xs text-zinc-600">
              Source: {document.source}
            </p>
          </div>
        ))}
      </div>

      <p className="mt-5 text-xs text-zinc-600">
        Qdrant · Hugging Face · Semantic search
      </p>

    </details>
  )
}
