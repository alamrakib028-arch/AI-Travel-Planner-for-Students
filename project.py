import google.generativeai as genai
import json

# Configure your API key
genai.configure(api_key="AIzaSyDabujHOBZN838DzXdyCjm1YyCfxlU69cc")

def generate_student_itinerary(destination, budget, days, interests):
    # Enforcing JSON output makes it easy to integrate with Maps APIs later
    prompt = f"""
    You are an expert budget travel planner for college students. 
    Create a highly detailed, realistic itinerary for a student visiting {destination}.
    
    Constraints:
    - Maximum Total Budget (excluding flights): ₹{budget} 
    - Duration: {days} days
    - Focus: {interests}
    
    Rules:
    1. Group locations by proximity so the student can walk or take cheap local transit.
    2. Prioritize free attractions, student-discounted venues, and affordable street food.
    3. Suggest budget hostels or student-friendly accommodations.
    
    Return the response ONLY as a valid JSON object with the following structure:
    {{
      "trip_overview": "Brief summary",
      "estimated_total_cost": "Integer value in INR",
      "daily_itinerary": [
        {{
          "day": 1,
          "locations": [
            {{"name": "Location Name", "type": "activity/food/transit", "estimated_cost_inr": 0, "why_it_fits_budget": "Explanation"}}
          ]
        }}
      ]
    }}
    """
    
    # Using Gemini 1.5 Flash for fast, cost-effective structured text generation
    model = genai.GenerativeModel('gemini-1.5-flash')
    
    # Force JSON output
    response = model.generate_content(
        prompt,
        generation_config=genai.GenerationConfig(
            response_mime_type="application/json",
        )
    )
    
    return json.loads(response.text)

# Example Usage
itinerary_data = generate_student_itinerary(
    destination="Goa", 
    budget=5000, 
    days=3, 
    interests="beaches, historical forts, cheap local seafood"
)

print(json.dumps(itinerary_data, indent=2))
import googlemaps

# Initialize Maps Client
gmaps = googlemaps.Client(key='AIzaSyC5TaRqJmhoL4BmBWN5s_Th9cDC4tLUeQs')

def calculate_transit_efficiency(location_list):
    """
    Takes a list of location strings for a single day and checks the walking/transit distance.
    """
    try:
        # Get distance matrix for the sequence of locations
        matrix = gmaps.distance_matrix(
            origins=location_list[:-1], 
            destinations=location_list[1:], 
            mode="transit" # or "walking"
        )
        
        # Logic to parse the matrix and flag if travel time > 45 mins between stops
        # ... 
        return matrix
    except Exception as e:
        return str(e)

# Example extraction from our AI JSON:
day_1_stops = [spot['name'] for spot in itinerary_data['daily_itinerary'][0]['locations']]
# Check if the AI's suggested route is actually efficient:
# distance_data = calculate_transit_efficiency(day_1_stops)