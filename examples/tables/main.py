# ui contains the components used to build NiceGUI pages.
from nicegui import ui

# The root function sets up the application's sub-pages and is passed to ui.run.
def root():
    # ui.sub_pages is a router: each URL pattern is associated with a page function.
    # Route parameters are passed to the matching function (for example lat and lon).
    ui.sub_pages({
        '/': table_page,
        '/map/{lat}/{lon}': map_page,
    }).classes('w-full')

# This function builds the landing page, which contains a table of locations.
def table_page():
    # ui.table receives row dictionaries. Each dictionary is one row, and keys such as
    # "name", "lat", and "lon" identify the values NiceGUI can display or use.
    # .on registers a browser row-click handler. The event arguments include the
    # clicked row, whose latitude and longitude are used to build the map URL.
    ui.table(rows=[
        {'name': 'New York', 'lat': 40.7119, 'lon': -74.0027},
        {'name': 'London', 'lat': 51.5074, 'lon': -0.1278},
        {'name': 'Tokyo', 'lat': 35.6863, 'lon': 139.7722},
    ]).props('flat bordered') \
        .on('row-click', lambda e: ui.navigate.to(f'/map/{e.args[1]["lat"]}/{e.args[1]["lon"]}'))

# Sub-page functions receive values extracted from the URL.
# Type hints indicate that lat and lon are expected to be floating-point numbers.
def map_page(lat: float, lon: float):
    # ui.leaflet creates an interactive map centered on the supplied coordinates.
    # zoom controls how close the initial map view is.
    ui.leaflet(center=(lat, lon), zoom=10)
    # ui.link creates a navigation link back to the table route.
    ui.link('Back to table', '/')

# ui.run starts the server and uses root to build the application.
ui.run(root)