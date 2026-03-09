"""
Phase 1: Data Extraction Pipeline
This script extracts Urban Green Space (UGS) and road networks from OpenStreetMap (OSM)
and downloads corresponding raster data (WorldPop, NDVI, NTL) from Google Earth Engine.
"""

import os
import osmnx as ox
import geopandas as gpd
import ee

# Initialize Google Earth Engine
# ee.Authenticate() # Uncomment for first-time use
ee.Initialize()

# Define relative paths for the project repository
DATA_DIR = "./data/raw"
OSM_DIR = os.path.join(DATA_DIR, "osm_greenspace")
GEE_DIR = os.path.join(DATA_DIR, "gee_rasters")
os.makedirs(OSM_DIR, exist_ok=True)
os.makedirs(GEE_DIR, exist_ok=True)

def fetch_osm_greenspace(city_name):
    """
    Extract green space polygons from OSM based on specific tags.
    """
    print(f"Fetching OSM Green Space for {city_name}...")
    tags = {'leisure': ['park', 'garden', 'recreation_ground'], 
            'landuse': ['grass', 'forest', 'recreation_ground']}
    
    try:
        # Fetch data using osmnx
        gdf = ox.geometries_from_place(city_name, tags=tags)
        # Filter only polygons and multipolygons
        gdf_poly = gdf[gdf.geometry.type.isin(['Polygon', 'MultiPolygon'])]
        
        # Save to relative path
        out_path = os.path.join(OSM_DIR, f"{city_name.replace(' ', '_')}_greenspace.geojson")
        gdf_poly.to_file(out_path, driver='GeoJSON')
        print(f"Saved: {out_path}")
    except Exception as e:
        print(f"Error fetching {city_name}: {e}")

def export_gee_rasters(city_name, bbox):
    """
    Export Sentinel-2 NDVI, WorldPop, and VIIRS NTL from GEE.
    (Conceptual function demonstrating the GEE pipeline)
    """
    region = ee.Geometry.Rectangle(bbox)
    
    # Example: Sentinel-2 NDVI (2023 Growing Season)
    s2 = ee.ImageCollection('COPERNICUS/S2_SR_HARMONIZED')\
           .filterBounds(region)\
           .filterDate('2023-01-01', '2023-12-31')\
           .filter(ee.Filter.lt('CLOUDY_PIXEL_PERCENTAGE', 10))\
           .median()
    ndvi = s2.normalizedDifference(['B8', 'B4']).rename('NDVI')
    
    # Export task (pseudo-code for batch export)
    # ee.batch.Export.image.toDrive(...)
    pass

if __name__ == "__main__":
    # Example usage for a subset of cities
    target_cities = ["Geneva, Switzerland", "Lagos, Nigeria", "Beijing, China"]
    
    for city in target_cities:
        fetch_osm_greenspace(city)
        # export_gee_rasters(city, bbox=[...])