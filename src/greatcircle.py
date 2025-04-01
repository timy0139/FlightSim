import math
import numpy
LON_MIN, LON_MAX = -7, 11
LAT_MIN, LAT_MAX = 43, 51


class GreatCircle:

    @staticmethod
    def cartesian_map_co_to_spherical_co(x, y, MAP_WIDTH, MAP_HEIGHT):
        lon = LON_MIN + (x / MAP_WIDTH) * (LON_MAX - LON_MIN)
        lat = LAT_MAX - (y / MAP_HEIGHT) * (LAT_MAX - LAT_MIN)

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
    def spherical_to_cartesian_co_2d(lon, lat, MAP_WIDTH, MAP_HEIGHT):
        x = MAP_WIDTH * (lon - LON_MIN)/(LON_MAX-LON_MIN)
        y = MAP_HEIGHT * (LAT_MAX - lat)/(LAT_MAX-LAT_MIN)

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
    def great_circle_point(lon_p1, lat_p1, lon_p2, lat_p2, MAP_WIDTH, MAP_HEIGHT, nb_pts=50):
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

            x, y = GreatCircle.spherical_to_cartesian_co_2d(lon, lat, MAP_WIDTH, MAP_HEIGHT)
            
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
    def great_circle_distance_cart_co_init(x1, y1, x2, y2, MAP_WIDTH, MAP_HEIGHT, R=6378):
        # on a des x, y en init

        lon1, lat1 = GreatCircle.cartesian_map_co_to_spherical_co(x1, y1, MAP_WIDTH, MAP_HEIGHT)
        lon2, lat2 = GreatCircle.cartesian_map_co_to_spherical_co(x2, y2, MAP_WIDTH, MAP_HEIGHT)

        return GreatCircle.great_circle_distance_spherical_co_init(lon1, lat1, lon2, lat2, R)

    @staticmethod
    def generate_path_pts(start_airport_co, end_airport_co, MAP_WIDTH, MAP_HEIGHT):
        lon1, lat1 = GreatCircle.cartesian_map_co_to_spherical_co(start_airport_co[0], start_airport_co[1], MAP_WIDTH, MAP_HEIGHT)
        lon2, lat2 = GreatCircle.cartesian_map_co_to_spherical_co(end_airport_co[0], end_airport_co[1], MAP_WIDTH, MAP_HEIGHT)

        return GreatCircle.great_circle_point(lon1, lat1, lon2, lat2, MAP_WIDTH, MAP_HEIGHT)




    
