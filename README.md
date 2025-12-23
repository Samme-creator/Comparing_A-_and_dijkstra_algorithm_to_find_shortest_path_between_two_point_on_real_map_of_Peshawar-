# **Project Description**
Project Overview

This project aims to compare A* and Dijkstra’s algorithm to find the shortest path between two points on a real road network of Peshawar city. Both algorithms are widely used in pathfinding and navigation systems, and this project evaluates their performance using real-world map data.

Data Collection

The road network data of Peshawar was collected from OpenStreetMap (OSM) using OSMID. This data includes information about road segments, intersections, and connectivity between different locations in the city.

Data Merging

The data obtained from OSM was provided in multiple files. These files were merged using Python and the pandas library to create a single, unified dataset. Merging ensured that all road and node information was available in one place for further processing.

Data Cleaning

After merging, the dataset contained inconsistencies such as missing values, unnecessary columns, and duplicate records.
Using Python, the data was cleaned and standardized to make it suitable for graph creation and algorithm implementation. The cleaned data represents a reliable road network of Peshawar.

Graph Construction

From the cleaned CSV files, a graph is created using nodes and edges:

Nodes represent intersections or points on the map

Edges represent roads connecting those points, along with distance or weight information

This graph structure is essential because both A* and Dijkstra’s algorithm work on graph-based data. The CSV files are used to generate this graph programmatically in Python.

Algorithm Implementation (Next Phase)

Once the graph is created:

Dijkstra’s algorithm will be applied to find the shortest path without using heuristics.

A* algorithm will be applied using heuristic information to guide the search more efficiently.

Comparison Objective

The main comparison between the two algorithms will be based on:

Shortest path length

Execution time

Performance on real-world road data

This comparison helps understand which algorithm performs better for real map navigation scenarios in Peshawar.

Conclusion

This project uses real map data, proper data preprocessing, and graph construction to fairly compare A* and Dijkstra’s algorithm. The results can be useful for navigation systems, route planning, and geographic information system applications.
