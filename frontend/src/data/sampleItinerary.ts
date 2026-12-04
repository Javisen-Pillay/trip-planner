import type { AITripResponse } from '../types/itinerary'

export const SAMPLE_BUDGET = 3000

export const sampleItinerary: AITripResponse = {
  status: 'sample',

  itinerary: {
    destination: 'Paris, France',

    summary:
      'A three-day cultural trip to Paris from Ottawa for one traveler, featuring museums, historic landmarks, local food and scenic walks. All costs are illustrative estimates and have not been verified.',

    duration: 3,
    currency: 'CAD',

    days: [
      {
        day: 1,
        title: 'Art and Historic Paris',

        activities: [
          {
            name: 'Louvre Museum',
            description:
              'Explore famous artworks and historic collections at one of the most renowned museums in the world.',
            location: 'Louvre Museum, Paris',
            time: '09:00 AM',
            estimated_cost: 35,
          },
          {
            name: 'Seine River Walk',
            description:
              'Enjoy a scenic walk along the Seine and discover historic bridges and architecture.',
            location: 'Seine River, Paris',
            time: '03:00 PM',
            estimated_cost: 0,
          },
        ],

        estimated_cost: 35,
      },
      {
        day: 2,
        title: 'Iconic Landmarks and Local Culture',

        activities: [
          {
            name: 'Eiffel Tower',
            description:
              'Visit the iconic Eiffel Tower and enjoy panoramic views of the city.',
            location: 'Champ de Mars, Paris',
            time: '10:00 AM',
            estimated_cost: 50,
          },
          {
            name: 'Explore Montmartre',
            description:
              'Discover charming streets, local artists and the historic Montmartre neighborhood.',
            location: 'Montmartre, Paris',
            time: '02:00 PM',
            estimated_cost: 0,
          },
        ],

        estimated_cost: 50,
      },
      {
        day: 3,
        title: 'Museums and Parisian Neighborhoods',

        activities: [
          {
            name: "Musée d'Orsay",
            description:
              'Discover Impressionist paintings and nineteenth-century European art.',
            location: "Musée d'Orsay, Paris",
            time: '10:00 AM',
            estimated_cost: 25,
          },
          {
            name: 'Latin Quarter',
            description:
              'Explore historic streets, independent bookstores and traditional Parisian cafés.',
            location: 'Latin Quarter, Paris',
            time: '03:00 PM',
            estimated_cost: 0,
          },
        ],

        estimated_cost: 25,
      },
    ],

    accommodation_estimate: 450,
    transportation_estimate: 1400,
    food_estimate: 180,
    total_estimated_cost: 2140,

    travel_tips: [
      'Check official attraction prices and opening hours before visiting.',
      'Compare round-trip flight prices before booking.',
      'Use public transportation to reduce local travel expenses.',
      'Allow additional time for international flights and airport transfers.',
    ],
  },

  warnings: [
    'This is a static demonstration itinerary, not a live AI-generated result.',
    'All prices are illustrative estimates and are not verified.',
  ],

  completed_agents: [],

  travel_data: {},

  retrieved_documents: [],

  budget_analysis: {},
}
