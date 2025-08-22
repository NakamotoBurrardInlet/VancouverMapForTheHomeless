# app.py
from flask import Flask, render_template, jsonify

app = Flask(__name__)

# Mock Data for British Columbia Resources
# In a real application, this data would come from a database,
# parsed from CSVs, or fetched from external APIs.
# I've included a diverse set of locations and types across BC.
# Latitudes and Longitudes are approximate for demonstration.
resources = [
    # Food Banks
    {
        "id": "fb1",
        "type": "Food Bank",
        "name": "Vancouver Food Bank - Main Branch",
        "address": "8345 Fraser St, Vancouver, BC V5X 4H1",
        "latitude": 49.2081,
        "longitude": -123.1009,
        "hours": "Mon, Wed, Fri: 9:00 AM - 3:00 PM",
        "contact": "604-876-3601",
        "description": "Provides healthy food to individuals and families in need.",
        "icon": "fa-bowl-food" # Font Awesome icon
    },
    {
        "id": "fb2",
        "type": "Food Bank",
        "name": "Surrey Food Bank",
        "address": "10726 135 St, Surrey, BC V3T 4C4",
        "latitude": 49.1865,
        "longitude": -122.8447,
        "hours": "Tue, Thu: 10:00 AM - 2:00 PM",
        "contact": "604-581-5443",
        "description": "Serving the community of Surrey with food assistance.",
        "icon": "fa-bowl-food"
    },
    {
        "id": "fb3",
        "type": "Food Bank",
        "name": "Victoria Food Bank",
        "address": "947 Fort St, Victoria, BC V8V 3K3",
        "latitude": 48.4239,
        "longitude": -123.3592,
        "hours": "Wed: 1:00 PM - 4:00 PM, Sat: 10:00 AM - 1:00 PM",
        "contact": "250-386-7643",
        "description": "Supporting food security in Victoria.",
        "icon": "fa-bowl-food"
    },
    # Shelters
    {
        "id": "sh1",
        "type": "Shelter",
        "name": "Directions Youth Services - Shelter",
        "address": "1138 Burrard St, Vancouver, BC V6Z 2L6",
        "latitude": 49.2810,
        "longitude": -123.1293,
        "hours": "24/7 Operation",
        "contact": "604-633-4882",
        "description": "Emergency shelter and support for youth.",
        "icon": "fa-bed" # Font Awesome icon
    },
    {
        "id": "sh2",
        "type": "Shelter",
        "name": "Abbotsford Transition House",
        "address": "Confidential Address, Abbotsford, BC",
        "latitude": 49.0504,
        "longitude": -122.3045,
        "hours": "24/7 Operation",
        "contact": "604-XXX-XXXX (Contact for confidential intake)",
        "description": "Safe haven for women and children fleeing violence.",
        "icon": "fa-bed"
    },
    {
        "id": "sh3",
        "type": "Shelter",
        "name": "Kelowna Women's Shelter",
        "address": "Confidential Address, Kelowna, BC",
        "latitude": 49.8878,
        "longitude": -119.4960,
        "hours": "24/7 Operation",
        "contact": "250-763-1040",
        "description": "Providing safety, support, and hope for women and children.",
        "icon": "fa-bed"
    },
    # Free Meals
    {
        "id": "fm1",
        "type": "Free Meal",
        "name": "Union Gospel Mission - Meal Program",
        "address": "601 E Hastings St, Vancouver, BC V6A 1R8",
        "latitude": 49.2801,
        "longitude": -123.0950,
        "hours": "Breakfast: 7:00 AM, Lunch: 12:00 PM, Dinner: 5:00 PM (Daily)",
        "contact": "604-253-3323",
        "description": "Serving meals to those in need in the Downtown Eastside.",
        "icon": "fa-utensils" # Font Awesome icon
    },
    {
        "id": "fm2",
        "type": "Free Meal",
        "name": "The Salvation Army Harbour Light - Meal",
        "address": "119 E Cordova St, Vancouver, BC V6A 1K7",
        "latitude": 49.2802,
        "longitude": -123.1005,
        "hours": "Call for schedule",
        "contact": "604-646-6800",
        "description": "Providing nourishment and hope to the community.",
        "icon": "fa-utensils"
    },
    {
        "id": "fm3",
        "type": "Free Meal",
        "name": "Our Place Society - Community Meals",
        "address": "919 Pandora Ave, Victoria, BC V8V 3P2",
        "latitude": 48.4286,
        "longitude": -123.3600,
        "hours": "Mon-Fri: Breakfast 7:30 AM, Lunch 12:00 PM, Dinner 5:00 PM",
        "contact": "250-388-7112",
        "description": "Serving meals and providing support to the homeless and vulnerable.",
        "icon": "fa-utensils"
    },
    # Drop-in Clinics
    {
        "id": "dc1",
        "type": "Drop-in Clinic",
        "name": "Seymour Health Centre - Walk-in Clinic",
        "address": "1290 Seymour St, Vancouver, BC V6B 3N9",
        "latitude": 49.2789,
        "longitude": -123.1245,
        "hours": "Mon-Fri: 9:00 AM - 5:00 PM",
        "contact": "604-683-1627",
        "description": "General walk-in medical services.",
        "icon": "fa-house-medical" # Font Awesome icon
    },
    {
        "id": "dc2",
        "type": "Drop-in Clinic",
        "name": "Evergreen Medical Clinic",
        "address": "1166 Pinetree Way, Coquitlam, BC V3B 8A6",
        "latitude": 49.2721,
        "longitude": -122.7844,
        "hours": "Mon-Sat: 9:00 AM - 6:00 PM",
        "contact": "604-944-9333",
        "description": "Walk-in services for urgent but non-emergency medical needs.",
        "icon": "fa-house-medical"
    },
    {
        "id": "dc3",
        "type": "Drop-in Clinic",
        "name": "Kamloops Walk-in Clinic",
        "address": "300 Columbia St, Kamloops, BC V2C 2T1",
        "latitude": 50.6720,
        "longitude": -120.3470,
        "hours": "Mon-Fri: 8:30 AM - 4:30 PM",
        "contact": "778-471-5501",
        "description": "Primary care services for walk-in patients.",
        "icon": "fa-house-medical"
    }
]

@app.route('/')
def index():
    """Renders the main map page."""
    # You would typically load a Mapbox Access Token securely here
    # For this example, it's passed directly to the template for client-side use.
    # In a production app, consider environment variables or server-side rendering
    # to avoid exposing sensitive keys in client-side code if the token has elevated privileges.
    # For public tokens, this is generally acceptable.
    mapbox_access_token = "YOUR_MAPBOX_ACCESS_TOKEN" # Replace with your actual Mapbox Public Access Token
    return render_template('index.html', mapbox_access_token=mapbox_access_token)

@app.route('/api/locations')
def get_locations():
    """Returns the list of resources as JSON."""
    return jsonify(resources)

if __name__ == '__main__':
    # Ensure you have your Mapbox Public Access Token for the map to work.
    # You can get one from mapbox.com after creating an account.
    # Replace "YOUR_MAPBOX_ACCESS_TOKEN" in the index() function above.
    app.run(debug=True, port=1111)
