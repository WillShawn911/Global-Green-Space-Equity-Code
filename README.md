Global Disparities in Urban Green Space Equity

Replication Code for Nature Cities Submission
Title: Global disparities in urban green space equity and the transformative potential of targeted pocket parks.

Overview

This repository contains the custom Python scripts used to process, analyze, and visualize the data for our global assessment of walking-distance green space accessibility across 118 major cities. The pipeline demonstrates how to extract OpenStreetMap (OSM) and Google Earth Engine (GEE) data, compute the modified Two-Step Floating Catchment Area (2SFCA) accessibility metrics, quantify disparities using population-weighted Gini coefficients, and simulate the "Equity Dividend" of targeted pocket park interventions.

Repository Structure

The code is divided into four distinct phases:

01_Data_Extraction.py: Automated extraction of green space polygons and road networks via OSMnx, and raster processing via the GEE API.

02_Accessibility_2SFCA.py: Implementation of the modified 2SFCA algorithm, integrating walking distance matrices with NDVI-weighted capacity.

03_Equity_and_Drivers.py: Calculation of Lorenz curves and Gini coefficients, followed by Random Forest regression and SHAP value attribution.

04_Simulation_and_Figures.py: Scenario modeling engine testing +10% green space expansion strategies (Mega-park vs. Targeted-deficit) and visualization generation.

Dependencies

To execute the scripts, the following Python libraries are required. We recommend setting up a virtual environment using conda:

pip install pandas numpy geopandas osmnx networkx scikit-learn shap matplotlib seaborn rasterio earthengine-api


Data Availability

The raw spatial datasets (GHSL-UCDB, WorldPop, Sentinel-2 NDVI) are too large to be hosted on GitHub. The final processed city-level accessibility outputs and Gini metrics required to run the Machine Learning and Simulation scripts (Phases 3 and 4) are hosted on Zenodo (DOI to be provided upon publication).

Please place the downloaded .csv and .geojson files into the ./data/processed/ directory before running the scripts.
