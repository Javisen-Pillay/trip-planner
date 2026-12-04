import api from './api'
import type { TripRequest, TripResponse } from '../types/trip'

export async function generateTrip(
  request: TripRequest,
): Promise<TripResponse> {
  const response = await api.post<TripResponse>(
    '/trips/generate',
    request,
  )

  return response.data
}