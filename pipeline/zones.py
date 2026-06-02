import cv2
import numpy as np

# Example polygon
ENTRY_ZONE = np.array([
    [1200, 0],
    [1700, 0],
    [1700, 1080],
    [1200, 1080]
])

def point_in_zone(point, zone):
    result = cv2.pointPolygonTest(
        zone,
        
        point,
        False
    )
    return result >= 0


# Test
test_point = (1300, 500)

if point_in_zone(test_point, ENTRY_ZONE):
    print("Point is inside ENTRY zone")
else:
    print("Point is outside ENTRY zone")
    
def get_zone(x, y):

    # Bottom shelf zones
    if y > 800:

        if x < 250:
            return "MAYBELLINE"

        elif x < 400:
            return "FACES"

        elif x < 550:
            return "LAKME"

        elif x < 700:
            return "SWISS_PLUS"

        elif x < 850:
            return "MARS_NYBAE"

        elif x < 1000:
            return "MENS_CARE"

        elif x < 1150:
            return "ALPS"

        elif x < 1300:
            return "LOREAL"

        else:
            return "BEAUTY"

    # Center display area
    return "FOH"    