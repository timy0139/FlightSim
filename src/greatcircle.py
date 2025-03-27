import math
import numpy
LON_MIN, LON_MAX = -15, 45
LAT_MIN, LAT_MAX = 30, 70


class GreatCircle:

    @staticmethod
    def cartesian_map_co_to_spherical_co(x, y, MAP_WIDTH, MAP_HEIGHT):
        lon = LON_MIN + (x / MAP_WIDTH) * (LON_MAX - LON_MIN)
        lat = LAT_MIN + (y / MAP_HEIGHT) * (LAT_MAX - LAT_MIN)

        return (lon, lat)
    
    @staticmethod
    def spherical_to_cartesian_co(lon, lat, R=6378):
        #x = R * cos(lat) * cos(lon)
        #y = R * cos(lat) * sin(lon)
        #z = R *sin(lat)
        lon_in_rad = math.radians(lon)
        lat_in_rad = math.radians(lat)

        x=R*math.cos(lat_in_rad)*math.cos(lon_in_rad)
        y=R*math.cos(lat_in_rad)*math.sin(lon_in_rad)
        z=R*math.sin(lat_in_rad)

        return numpy.array([x, y, z])
    
    @staticmethod
    def angular_distance(vector1, vector2):
        # cosθ = (p1⋅p2)/(||p1||*||p2||)
        # θ = arccos(...)
        # resultat en radian
        produit_scalaire = vector1[0]*vector2[0] + vector1[1]*vector2[1] + vector1[2]*vector2[2]

        norme_v1 = (vector1[0]**2 + vector1[1]**2 + vector1[2]**2)**0.5
        norme_v2 = (vector2[0]**2 + vector2[1]**2 + vector2[2]**2)**0.5

        cos_theta = produit_scalaire/(norme_v1*norme_v2)

        if (cos_theta >= -1 and cos_theta <= 1):
            return math.acos(cos_theta)
        return 0
    

    @staticmethod
    def great_cirlce_point(lon_p1, lat_p1, lon_p2, lat_p2, MAP_WIDTH, MAP_HEIGHT, nb_pts=50):
        p1:list = GreatCircle.great_cirlce_point(lon_p1, lat_p1)
        p2:list = GreatCircle.great_cirlce_point(lon_p2, lat_p2)

        theta = GreatCircle.angular_distance(p1, p2)

        points_list = []

        #p = sin((1-t)0)/sin0 P1 + sin(t0)/sin0 P2

        for i in range(nb_pts+1):
            t = i/nb_pts
            #sin((1-t)*0)
            sin_1_moins_t_fois_theta = math.sin((1-t)*theta)
            sin_theta = math.sin(theta)
            sin_t_fois_theta = math.sin(t*theta)
            p_t = (sin_1_moins_t_fois_theta/sin_theta)*p1 + (sin_t_fois_theta/sin_theta) * p2

            x, y, z = p_t

            #tangente de l'arc moitié

            lat_rad = math.atan2(z, (x**2+y**2)**0.5)
            lon_rad = math.atan2(y, x)

            lat = math.degrees(lat_rad)
            lon = math.degrees(lon_rad)

            x = MAP_WIDTH * (lon - LON_MIN)/(LON_MAX-LON_MIN)
            y = MAP_HEIGHT * (lat - LAT_MIN)/(LAT_MAX-LAT_MIN)

            points_list.append((x, y))

        return points_list
    

    @staticmethod
    def generate_path_pts(start_airport, end_airport, MAP_WIDTH, MAP_HEIGHT):
        lat1, lon1 = GreatCircle.cartesian_map_co_to_spherical_co(start_airport.x, start_airport.y)
        lat2, lon2 = GreatCircle.cartesian_map_co_to_spherical_co(end_airport.x, end_airport.y)

        return GreatCircle(lat1, lon1, lat2, lon2, MAP_WIDTH, MAP_HEIGHT)





    
