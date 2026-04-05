import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt

# -------------------------------
# LOAD DATA
# -------------------------------
df = pd.read_csv("clean_jobs.csv")

# -------------------------------
# CLEAN CITY NAMES
# -------------------------------
df['location'] = df['location'].str.split(',').str[0]

# Count jobs per city
city_counts = df['location'].value_counts().reset_index()
city_counts.columns = ['city', 'job_count']

# -------------------------------
# MANUAL LAT-LONG (IMPORTANT)
# -------------------------------
city_coords = {
    "Mumbai": (19.0760, 72.8777),
    "Bangalore": (12.9716, 77.5946),
    "Delhi": (28.7041, 77.1025),
    "Hyderabad": (17.3850, 78.4867),
    "Chennai": (13.0827, 80.2707),
    "Pune": (18.5204, 73.8567),
    "Kolkata": (22.5726, 88.3639),
    "Ahmedabad": (23.0225, 72.5714),
    "Jaipur": (26.9124, 75.7873),
    "Noida": (28.5355, 77.3910),
    "Gurgaon": (28.4595, 77.0266)
}

# Map coordinates
city_counts['lat'] = city_counts['city'].map(lambda x: city_coords.get(x, (None, None))[0])
city_counts['lon'] = city_counts['city'].map(lambda x: city_coords.get(x, (None, None))[1])

# Remove cities without coords
city_counts = city_counts.dropna()

# -------------------------------
# CONVERT TO GEODATAFRAME
# -------------------------------
gdf = gpd.GeoDataFrame(
    city_counts,
    geometry=gpd.points_from_xy(city_counts.lon, city_counts.lat)
)

# -------------------------------
# LOAD INDIA MAP
# -------------------------------
world = gpd.read_file(gpd.datasets.get_path('naturalearth_lowres'))
india = world[world.name == "India"]

# -------------------------------
# PLOT MAP 🔥
# -------------------------------
fig, ax = plt.subplots(figsize=(10, 10))

india.plot(ax=ax, color='lightgrey')

gdf.plot(
    ax=ax,
    markersize=gdf['job_count'] * 2,
    color='red',
    alpha=0.6
)

plt.title("Job Distribution Across Indian Cities", fontsize=14, weight='bold')
plt.show()