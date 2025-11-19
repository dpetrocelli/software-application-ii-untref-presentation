import pandas as pd
import geopandas as gpd

#import shapely
from shapely.geometry import Point

buenos_aires = Point (-38.20 , 24.25)

print (f" que tipo de clase soy: {type(buenos_aires)} ")
print (buenos_aires.geom_type)