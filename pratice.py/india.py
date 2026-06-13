import plotly.express as px
import pandas as pd
import requests
import plotly.io as pio

# Set the renderer specifically for Google Colab
pio.renderers.default = 'colab'

# 1. Load GeoJSON for Indian States from a reliable source
repo_url = 'https://raw.githubusercontent.com/johan/world.geo.json/master/countries/IND.geo.json'
india_states = requests.get(repo_url).json()

# 2. Create sample data for Indian States and Population
data = {
    "State": ["Andaman and Nicobar Islands", "Andhra Pradesh", "Arunachal Pradesh", "Assam", "Bihar", "Chandigarh", "Chhattisgarh", "Dadra and Nagar Haveli", "Daman and Diu", "Goa", "Gujarat", "Haryana", "Himachal Pradesh", "Jammu and Kashmir", "Jharkhand", "Karnataka", "Kerala", "Lakshadweep", "Madhya Pradesh", "Maharashtra", "Manipur", "Meghalaya", "Mizoram", "Nagaland", "Orissa", "Puducherry", "Punjab", "Rajasthan", "Sikkim", "Tamil Nadu", "Tripura", "Uttar Pradesh", "Uttaranchal", "West Bengal"],
    "Population": [380581, 49506799, 1383727, 31205576, 104099452, 1055450, 25545198, 343709, 243247, 1458545, 60439692, 25351462, 6864602, 12267013, 32988134, 61095297, 33406061, 64473, 72626809, 112374333, 2570390, 2966889, 1097206, 1978502, 41974218, 1247953, 27743338, 68548437, 610577, 72147030, 3673917, 199812341, 10086292, 91276115]
}
df_india = pd.DataFrame(data)

# 3. Create the map
fig = px.choropleth(
    df_india,
    geojson=india_states,
    featureidkey='properties.name', 
    locations='State',
    color='Population',
    color_continuous_scale="Reds",
    title='India Population by State (Hover for details)',
    labels={'Population': 'Total Population'}
)

fig.update_geos(fitbounds="locations", visible=False)

# Explicitly show the figure
fig.show()