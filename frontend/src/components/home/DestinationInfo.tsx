import {
  MapPin,
  CloudSun,
  ArrowUpRight,
} from 'lucide-react'

import type { TravelData } from '../../types/itinerary'

interface Props {
  data: TravelData
}

export default function DestinationInfo({ data }: Props) {
  const {
    location,
    destination_info,
    weather,
  } = data

  return (
    <div className="space-y-5">

      {location && (
        <div className="rounded-lg border border-zinc-200 bg-white p-6">
          <div className="mb-4 flex items-center gap-2">
            <MapPin
              size={18}
              className="text-violet-700"
            />

            <h3 className="font-semibold text-zinc-900">
              Destination information
            </h3>
          </div>

          <div className="grid gap-5 sm:grid-cols-3">
            <div>
              <p className="text-xs text-zinc-600">
                City
              </p>
              <p className="mt-1 font-medium text-zinc-900">
                {location.name}
              </p>
            </div>

            <div>
              <p className="text-xs text-zinc-600">
                Country
              </p>
              <p className="mt-1 font-medium text-zinc-900">
                {location.country}
              </p>
            </div>

            <div>
              <p className="text-xs text-zinc-600">
                Timezone
              </p>
              <p className="mt-1 font-medium text-zinc-900">
                {location.timezone}
              </p>
            </div>
          </div>

          <p className="mt-4 text-xs text-zinc-600">
            Location data from Open-Meteo / GeoNames.
          </p>
        </div>
      )}

      {weather && (
        <div className="rounded-lg border border-zinc-200 bg-white p-6">
          <div className="mb-4 flex items-center gap-2">
            <CloudSun
              size={19}
              className="text-violet-700"
            />

            <h3 className="font-semibold text-zinc-900">
              Weather forecast
            </h3>
          </div>

          {weather.available ? (
            <div className="grid gap-3 sm:grid-cols-3">
              {weather.forecast?.map((day) => (
                <div
                  key={day.date}
                  className="rounded-md border border-zinc-200 bg-zinc-50 p-4"
                >
                  <p className="text-xs text-zinc-600">
                    {day.date}
                  </p>

                  <p className="mt-2 text-2xl font-semibold text-zinc-900">
                    {day.max_temperature ?? '—'}°C
                  </p>

                  <p className="mt-1 text-sm text-zinc-600">
                    Low: {day.min_temperature ?? '—'}°C
                  </p>

                  <p className="mt-3 text-sm text-zinc-700">
                    {day.conditions}
                  </p>

                  <p className="mt-1 text-xs text-zinc-600">
                    Rain: {day.rain_probability ?? '—'}%
                  </p>
                </div>
              ))}
            </div>
          ) : (
            <p className="text-sm text-zinc-600">
              {weather.message}
            </p>
          )}

          <a
            href="https://open-meteo.com/"
            target="_blank"
            rel="noopener noreferrer"
            className="mt-4 inline-flex items-center gap-1 text-xs text-violet-700"
          >
            Weather data by Open-Meteo
            <ArrowUpRight size={13} />
          </a>
        </div>
      )}

      {destination_info && (
        <div className="rounded-lg border border-zinc-200 bg-white p-6">
          <h3 className="mb-3 font-semibold text-zinc-900">
            About {destination_info.title}
          </h3>

          <p className="text-sm leading-relaxed text-zinc-700">
            {destination_info.summary}
          </p>

          {destination_info.url.startsWith(
            'https://en.wikipedia.org/'
          ) && (
            <a
              href={destination_info.url}
              target="_blank"
              rel="noopener noreferrer"
              className="mt-4 inline-flex items-center gap-1 text-sm font-medium text-violet-700"
            >
              Read on Wikipedia
              <ArrowUpRight size={14} />
            </a>
          )}

          <p className="mt-3 text-xs text-zinc-600">
            Extract from Wikipedia. Text attribution
            and licensing details are available on the
            source article.
          </p>
        </div>
      )}
    </div>
  )
}
