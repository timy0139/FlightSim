import math
import numpy
import utils

LON_MIN, LON_MAX = utils.LON_MIN, utils.LON_MAX
LAT_MIN, LAT_MAX = utils.LAT_MIN, utils.LAT_MAX

#LON_MIN, LON_MAX = -16.5454, 53.5906 
#LAT_MIN, LAT_MAX = 29.365, 70.64

LAT_MIN_RAD = math.radians(LAT_MIN)
LAT_MAX_RAD = math.radians(LAT_MAX)
Y_MERCATOR_MIN = math.log(math.tan(math.pi/4 + LAT_MIN_RAD/2))
Y_MERCATOR_MAX = math.log(math.tan(math.pi/4 + LAT_MAX_RAD/2))

# changement, refonte car la projection sur y de la carte n'etait pas bonne.
# on utilise une projection mercator et non pas une simple projection spherique
class GreatCircle:

    @staticmethod
    def cartesian_map_co_to_spherical_co(x, y):
        # converstion Mercator vzrs spherical (lon, lat en deg)
        lon = LON_MIN + (x / utils.MAP_WIDTH) * (LON_MAX - LON_MIN)
        y_normalized = y / utils.MAP_HEIGHT
        y_mercator = Y_MERCATOR_MAX - y_normalized * (Y_MERCATOR_MAX - Y_MERCATOR_MIN)
        t = math.exp(y_mercator)
        lat_rad = 2 * (math.atan(t) - math.pi/4)
        lat = math.degrees(lat_rad)
        return (lon, lat)
    

    @staticmethod
    def cartesian_3d_to_spherical_co(x, y, z):
        #tangente de l'arc moitié
        lat_rad = math.atan2(z, (x**2+y**2)**0.5)
        lon_rad = math.atan2(y, x)

        return (lon_rad, lat_rad)
    
    
    @staticmethod
    def spherical_to_cartesian_co_3d(lon, lat, R=6378):
        #x = R * cos(lat) * cos(lon)
        #y = R * cos(lat) * sin(lon)
        #z = R *sin(lat)
        lon_in_rad = math.radians(lon)
        lat_in_rad = math.radians(lat)

        x=R*math.cos(lat_in_rad)*math.cos(lon_in_rad)
        y=R*math.cos(lat_in_rad)*math.sin(lon_in_rad)
        z=R*math.sin(lat_in_rad)

        return numpy.array([x, y, z]) # numpy car plus facile pour les calculs plus tard
    

    @staticmethod
    def spherical_to_cartesian_co_2d(lon, lat):
        x = utils.MAP_WIDTH * (lon - LON_MIN) / (LON_MAX - LON_MIN)
        lat_rad = math.radians(lat)
        y_mercator = math.log(math.tan(math.pi/4 + lat_rad/2))
        y = utils.MAP_HEIGHT * (Y_MERCATOR_MAX - y_mercator) / (Y_MERCATOR_MAX - Y_MERCATOR_MIN)
        return x, y


    @staticmethod
    def angular_distance(vector1, vector2):
        # cosθ = (p1⋅p2)/(||p1||*||p2||)
        # θ = arccos(...)
        # resultat en radian
        produit_scalaire = vector1[0]*vector2[0] + vector1[1]*vector2[1] + vector1[2]*vector2[2]

        norme_v1 = (vector1[0]**2 + vector1[1]**2 + vector1[2]**2)**0.5
        norme_v2 = (vector2[0]**2 + vector2[1]**2 + vector2[2]**2)**0.5

        cos_theta = produit_scalaire/(norme_v1*norme_v2)

        cos_theta = min(1.0, max(-1.0, cos_theta))
        return math.acos(cos_theta)
    

    @staticmethod
    def great_circle_point(lon_p1, lat_p1, lon_p2, lat_p2, nb_pts=30):
        p1:list = GreatCircle.spherical_to_cartesian_co_3d(lon_p1, lat_p1)
        p2:list = GreatCircle.spherical_to_cartesian_co_3d(lon_p2, lat_p2)
        theta = GreatCircle.angular_distance(p1, p2)
        points_list = []
        if theta < 1e-6:  # Ajout : cas limite pour eviter la 
            return [0]

        #p = sin((1-t)0)/sin0 P1 + sin(t0)/sin0 P2
        for i in range(nb_pts+1):
            t = i/nb_pts
            #sin((1-t)*0)
            x, y, z = GreatCircle.parametrisationFormuleGreatCircle(theta, t, p1, p2)

            lon_rad, lat_rad = GreatCircle.cartesian_3d_to_spherical_co(x, y, z)

            lat = math.degrees(lat_rad)
            lon = math.degrees(lon_rad)

            x, y = GreatCircle.spherical_to_cartesian_co_2d(lon, lat)
            
            points_list.append((x, y))

        return points_list
    

    #Paramétrisation de l’arc de grand cercle formule
    @staticmethod 
    def parametrisationFormuleGreatCircle(theta, t, p1, p2):
        sin_1_moins_t_fois_theta = math.sin((1-t)*theta)
        sin_theta = math.sin(theta)
        sin_t_fois_theta = math.sin(t*theta)
        p_t = (sin_1_moins_t_fois_theta/sin_theta)*p1 + (sin_t_fois_theta/sin_theta) * p2

        return p_t

    
    @staticmethod
    def great_circle_distance_spherical_co_init(lon1, lat1, lon2, lat2, R=6378):
        #on a des lon et lat en init
        # D = R 0 avec 0 la distance angulaire (adaptation de la Formule de la distance orthodromique de Haversine)
        v1 = GreatCircle.spherical_to_cartesian_co_3d(lon1, lat1, R)
        v2 = GreatCircle.spherical_to_cartesian_co_3d(lon2, lat2, R)

        theta = GreatCircle.angular_distance(v1, v2)

        return R*theta

    @staticmethod
    def great_circle_distance_cart_co_init(x1, y1, x2, y2, R=6378):
        # on a des x, y en init

        lon1, lat1 = GreatCircle.cartesian_map_co_to_spherical_co(x1, y1)
        lon2, lat2 = GreatCircle.cartesian_map_co_to_spherical_co(x2, y2)

        return GreatCircle.great_circle_distance_spherical_co_init(lon1, lat1, lon2, lat2, R)

    @staticmethod
    def generate_path_pts(start_airport_co, end_airport_co):
        lon1, lat1 = GreatCircle.cartesian_map_co_to_spherical_co(start_airport_co[0], start_airport_co[1])
        lon2, lat2 = GreatCircle.cartesian_map_co_to_spherical_co(end_airport_co[0], end_airport_co[1])

        return GreatCircle.great_circle_point(lon1, lat1, lon2, lat2)




    
