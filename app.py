from PIL import Image 
from scipy import ndimage
import numpy as np
import sys
import math
import bisect
import random

# note: first element in tuple is y, second element is x

IMAGE_NAME = "balnea"
IMAGE_EXT = ".png"
INTR_RADIUS = 5
EDGE_ROW_NUM = 8

def idx_search(arr, target):
    return bisect.bisect_left(arr, target)

def manhattan_dist(point1, point2):
    """
    Calculates the Manhattan distance between two points (lists/tuples).
    Points must be of the same dimension.
    """
    distance = sum(abs(p1 - p2) for p1, p2 in zip(point1, point2))
    return distance

def points_in_range(a,lower_bound,upper_bound):
    """
    Returns a sublist of tuples where the first element of the tuple is contained between the two
    values v1 and v2. Uses binary search for optimization.
    """
    def by_x(e):
        return e[1]
    
    start_index = bisect.bisect_left(a, lower_bound, key=by_x)
    end_index = bisect.bisect_right(a, upper_bound, key=by_x)
    return a[start_index:end_index]

def min_dist(p, e_all, e_rows):
    """
    Returns the shortest possible distance from point z to any point in e_all. e_all is a list of points sorted
    by x coordinate. e_rows is a list of sorted lists of points, where each list only contains points in
    a certain range of y coordinates.
    """
    # function for doing binary search by x
    def by_x(e):
        return e[1]

    # first, find the closest point in terms of x, using binary search
    idx = bisect.bisect(e_all, p, key=by_x)
    if idx == len(e_all):
        return sys.float_info.max
    dist = manhattan_dist(p,e_all[idx])
    i = 0
    while(e_all)

    # next, search all the points in this range, lowering the dist over time
    



# returns a sorted list of all unique colors in the image
def get_colors(arr):
    colors = []
    for p in np.nditer(arr):
        if p not in colors:
            colors.append(p.item())
            # print(p.item(), end=' ')
    colors.sort()
    return colors

# returns a new array with ascending number values instead of colors
def data_from_colors(arr, colors):
    map_from = np.array(colors)
    map_to = np.arange(len(colors))

    mapping = np.arange(colors[-1]+1)
    mapping[map_from] = [map_to]
    result = mapping[arr]
    return result

def find_edges(arr, colors_num):
    """
    Finds all the points that are adjacent to points with a lower z value on the heightmap. Returns
    two lists of these points. (1): A sorted list for each z value on the heightmap, each contained in
    another list. (2): A sorted list of points in each "row" across the heightmap (given by EDGE_ROW_NUM),
    each of these lists for a given z value is contained in a list, and each z list is contained in one
    list (which is returned).
    """

    # sorting key to sort by x value
    def by_x(p):
        return p[1]

    # function that detects a drop in elevation
    def detect_drop(k):
        center = k[4]
        min_adj = min(k[1],k[3],k[5],k[7])
        if min_adj < center:
            return center
        else:
            return 0
    
    # apply function to image
    e = ndimage.generic_filter(arr,detect_drop,size=3)

    # organize edges into sorted arrays
    e_all = [[] for _ in range(colors_num+1)] # list of all points unsorted by rows
    e_rows = [[[] for _ in range(EDGE_ROW_NUM)] for _ in range(colors_num+1)] # lists split by rows
    row_height = HEIGHT / EDGE_ROW_NUM

    it = np.nditer(e, flags=['multi_index'])
    for x in it:
        e_all[x].append(it.multi_index)
        row_num = math.floor(it.multi_index[0] / row_height) # integer division is rounding down
        e_rows[x][row_num].append(it.multi_index)
    
    for i in range(colors_num+1):
        e_all[i].sort(key=by_x)
        for point_list in e_rows[i]:
            point_list.sort(key=by_x)
    
    return e_all, e_rows
    

def interpolate(h, colors_num):
    print("Calculating edges...",end="\r")
    e_all, e_rows = find_edges(h,colors_num)
    print("Calculating edges... done.")

    it = np.nditer(h,flags=['multi_index'])
    for z in it:

    

# --- main ---

# open image
print("Opening image...",end="\r")
img = Image.open("images/"+IMAGE_NAME+IMAGE_EXT)
# convert to grayscale
img = img.convert("L")
print("Opening image... done.")

# process image to heightmap data array
print("Converting image to heightmap data...",end="\r")
img_array = np.asarray(img, dtype=np.uint8)
HEIGHT = img_array.shape[0]
WIDTH = img_array.shape[1]
colors = get_colors(img_array)
data = data_from_colors(img_array, colors)
print("Converting image to heightmap data... done.")

# test edges function
e_arr = edges(data,len(colors))

"""
# do interpolation calculations
interpolated = interpolate(data)

# save array as file
print("Saving heightmap to file...",end=" ")
np.save("saved/"+IMAGE_NAME,interpolated)
print("done.")

# show array as image
print("Converting heightmap to image...",end=" ")
interpolated = interpolated * (255 / len(colors))
interpolated = interpolated.astype(np.int32)
img_output = Image.fromarray(interpolated)
img_output.show()
print("done.")
"""