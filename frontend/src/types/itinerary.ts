export interface Activity {
  name: string
  description: string
  location: string
  time: string
  estimated_cost: number
}

export interface DayPlan {
  day: number
  title: string
  activities: Activity[]
  estimated_cost: number
}

export interface Itinerary {
  destination: string
  summary: string
  duration: number
  currency: string
  days: DayPlan[]
  accommodation_estimate: number
  transportation_estimate: number
  food_estimate: number
  total_estimated_cost: number
  travel_tips: string[]
}

export interface DestinationLocation {
  name: string
  country: string
  latitude: number
  longitude: number
  timezone: string
}

export interface DestinationInfo {
  title: string
  summary: string
  url: string
  source: string
}

export interface WeatherDay {
  date: string
  max_temperature: number | null
  min_temperature: number | null
  rain_probability: number | null
  conditions: string
}

export interface WeatherData {
  available: boolean
  forecast?: WeatherDay[]
  message?: string
  temperature_unit?: string
  source?: string
}

export interface TravelData {
  destination?: string
  location?: DestinationLocation | null
  destination_info?: DestinationInfo | null
  weather?: WeatherData
}

export interface AITripResponse {
  status: string
  itinerary: Itinerary
  warnings: string[]
  completed_agents: string[]
  travel_data?: TravelData
  retrieved_documents?: RetrievedDocument[]
  budget_analysis?: Partial<BudgetAnalysis>
}

export interface RetrievedDocument {
  id: number
  destination: string
  category: string
  title: string
  content: string
  source: string
  score: number
}
export interface BudgetAnalysis {
  currency: string
  total_budget: number
  total_cost: number
  remaining_budget: number
  budget_utilization: number
  within_budget: boolean
  cost_per_traveler: number
  daily_cost_per_traveler: number
  warnings: string[]
  prices_verified: boolean
}
