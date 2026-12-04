import api from './api'
import type { TripRequest } from '../types/trip'
import type { AITripResponse } from '../types/itinerary'

export async function generateAITrip(
  trip: TripRequest,
): Promise<AITripResponse> {
  const response = await api.post<AITripResponse>(
    '/ai/demo',
    trip,
    { timeout: 240000 },
  )

  return response.data
}
