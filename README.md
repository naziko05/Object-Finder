# ObjectFinder

#### Description:

Object Finder is a web-based application for exploring a dataset of celestial objects and retrieving information based on any combination of the parameters provided. The project combines Python, SQLite, and Flask to create a simple, intuitive interface that can handle both text and numeric searches efficiently.

The dataset contains detailed orbital and physical parameters of celestial objects, such as asteroids, comets, and other minor planets. The columns include Object Name, Object Classification, Epoch (TDB), Orbit Axis (AU), Orbit Eccentricity, Orbit Inclination (deg), Perihelion Argument (deg), Node Longitude (deg), Mean Anomaly (deg), Perihelion Distance (AU), Aphelion Distance (AU), Orbital Period (yr), Minimum Orbit Intersection Distance (AU), Orbital Reference, and Asteroid Magnitude. Users can filter by any combination of these fields, even leaving most fields blank if desired, and the application returns all matching objects with their full data.

## Project Structure

- `app.py`: The main Flask application file. It contains the routes and logic for handling GET and POST requests. The `/` route renders the search form and handles the search queries. User inputs are dynamically converted into SQL queries that run against the SQLite database, handling both numeric and text values and ensuring case-insensitive searches for text fields. The results are displayed back to the user in a table.

- `import.py`: This script reads the CSV dataset (`orbits.csv`) and imports it into a SQLite database (`orbits.db`). It includes error handling to safely convert numeric fields and gracefully handles missing or non-numeric values (such as "n/a") by storing them as NULL in the database. This allows the application to function correctly even if the dataset contains incomplete or inconsistent data.

- `orbits.csv`: The raw dataset containing all celestial object data. This CSV is the source of the database and is included in the project for reproducibility, so the database can be regenerated if needed.

- `orbits.db`: The SQLite database created by `import.py`. It stores all the object data in a structured format, enabling fast querying and filtering by the web application.

- `templates/index.html`: The HTML template for the Flask application. It contains a dynamic form with an input field for each column in the dataset. It also displays search results in a table, handling both the case where no results are found and the case where multiple results match. The template uses Jinja2 syntax to dynamically generate the form fields and results table based on the dataset.
