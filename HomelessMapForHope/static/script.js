// static/script.js

// Initialize Mapbox with your access token
mapboxgl.accessToken = MAPBOX_ACCESS_TOKEN; // MAPBOX_ACCESS_TOKEN is passed from Flask in index.html

let map; // Declare map globally so it can be accessed by different functions
let allMarkers = []; // To store all markers for easy filtering/resetting

// Function to initialize the map and load data
async function initializeMap() {
    // If map already exists, remove it before re-initializing
    if (map) {
        map.remove();
    }

    map = new mapboxgl.Map({
        container: 'map', // container ID
        style: 'mapbox://styles/mapbox/streets-v12', // style URL
        center: [-123.1207, 49.2827], // Starting position [lng, lat] for Vancouver, BC
        zoom: 9 // Starting zoom level
    });

    // Add navigation control (zoom and compass)
    map.addControl(new mapboxgl.NavigationControl(), 'top-right');

    // Fetch locations from Flask backend
    try {
        const response = await fetch('/api/locations');
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        const locations = await response.json();
        addMarkersToMap(locations);
    } catch (error) {
        console.error("Error fetching locations:", error);
        // Display a user-friendly message
        document.getElementById('map').innerHTML = `
            <div class="flex items-center justify-center h-full text-red-600 font-semibold text-xl">
                Error loading map data. Please try again later.
            </div>
        `;
    }
}

// Function to add markers to the map
function addMarkersToMap(locations) {
    // Clear existing markers if any
    allMarkers.forEach(marker => marker.remove());
    allMarkers = [];

    locations.forEach(location => {
        // Create a custom HTML element for your marker
        const el = document.createElement('div');
        el.className = 'marker-icon';
        // Add Font Awesome icon based on resource type
        let iconColor = '';
        switch (location.type) {
            case 'Food Bank':
                iconColor = 'text-green-600';
                break;
            case 'Shelter':
                iconColor = 'text-purple-600';
                break;
            case 'Free Meal':
                iconColor = 'text-yellow-600';
                break;
            case 'Drop-in Clinic':
                iconColor = 'text-red-600';
                break;
            default:
                iconColor = 'text-blue-600';
        }
        el.innerHTML = `<i class="fa-solid ${location.icon} ${iconColor} text-3xl"></i>`;


        // Create a popup for each marker
        const popup = new mapboxgl.Popup({ offset: 25 }).setHTML(
            `<h3 class="font-bold text-lg text-gray-900">${location.name}</h3>` +
            `<p class="text-sm text-gray-700 mb-1">${location.address}</p>` +
            `<p class="text-xs text-gray-600 mb-1"><span class="font-semibold">Type:</span> ${location.type}</p>` +
            (location.hours ? `<p class="text-xs text-gray-600 mb-1"><span class="font-semibold">Hours:</span> ${location.hours}</p>` : '') +
            (location.contact ? `<p class="text-xs text-gray-600"><span class="font-semibold">Contact:</span> ${location.contact}</p>` : '') +
            (location.description ? `<p class="text-xs text-gray-600 mt-2">${location.description}</p>` : '')
        );

        // Add marker to the map
        const marker = new mapboxgl.Marker({ element: el })
            .setLngLat([location.longitude, location.latitude])
            .setPopup(popup) // sets a popup on this marker
            .addTo(map);

        allMarkers.push(marker); // Store the marker
    });
}

// Function to filter markers based on selected type
async function filterMarkers() {
    const selectedType = document.getElementById('type-filter').value;
    const response = await fetch('/api/locations');
    const locations = await response.json();

    const filteredLocations = selectedType === 'All'
        ? locations
        : locations.filter(loc => loc.type === selectedType);

    addMarkersToMap(filteredLocations); // Re-add filtered markers
}

// Event Listeners
document.addEventListener('DOMContentLoaded', initializeMap);
document.getElementById('type-filter').addEventListener('change', filterMarkers);
document.getElementById('reset-map').addEventListener('click', initializeMap); // Reset button to show all locations and re-center


// Custom CSS for marker icons (optional, could be in style.css as well)
// This is to ensure the icon is always visible and positioned correctly
const style = document.createElement('style');
style.innerHTML = `
    .marker-icon {
        display: block;
        cursor: pointer;
        /* Adjust for icon positioning */
        transform: translate(-50%, -100%); /* Centers the base of the icon on the coordinate */
    }
`;
document.head.appendChild(style);
