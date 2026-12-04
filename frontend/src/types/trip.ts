export interface TripRequest {
  destination: string
  departureCity: string
  startDate: string
  endDate: string
  budget: number
  travelers: number
  interests: string[]
}

export interface TripResponse {
  status: string
  destination: string
  departureCity: string
  duration: number
  totalBudget: number
  dailyBudget: number
  travelers: number
  interests: string[]
  message: string
}