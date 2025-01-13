from database.DB_connect import DBConnect
from model.state import State
from model.sighting import Sighting


class DAO():
    def __init__(self):
        pass


    @staticmethod
    def get_all_states():
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("Connessione fallita")
        else:
            cursor = cnx.cursor(dictionary=True)
            query = """select * 
                    from state s"""
            cursor.execute(query)

            for row in cursor:
                result.append(
                    State(**row))

            cursor.close()
            cnx.close()
        return result

    @staticmethod
    def get_all_sightings():
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("Connessione fallita")
        else:
            cursor = cnx.cursor(dictionary=True)
            query = """select * 
                    from sighting s 
                    order by `datetime` asc """
            cursor.execute(query)

            for row in cursor:
                result.append(Sighting(**row))
            cursor.close()
            cnx.close()
        return result

    @staticmethod
    def getLATMax():
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """select MAX(s.latitude) as max, MIN(s.latitude) as min from sighting s """
        cursor.execute(query)
        for row in cursor:
            result.append((row["max"], row["min"]))
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getLONMax():
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """select MAX(s.longitude) as max, MIN(s.longitude) as min from sighting s  """
        cursor.execute(query)
        for row in cursor:
            result.append((row["max"], row["min"]))
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getForme():
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """ select distinct s.shape from sighting s  """
        cursor.execute(query)
        for row in cursor:
            result.append(row["shape"])
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getNodi( lat, forma, long):
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """select  distinct  s.id as id from state s , sighting s2 
                    where s.id=s2.state and s.lat> %s and s2.shape = %s 
                    and s.lng> %s """
        cursor.execute(query,(lat,forma,long,))
        for row in cursor:
            result.append(row["id"])
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getArchi(nodo1, nodo2):
        result=0
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)
        query = """select count(n.state1) as count from neighbor n  where n.state1= %s and n.state2 =%s """
        cursor.execute(query, (nodo1, nodo2, ))
        for row in cursor:
            result=row["count"]
        cursor.close()
        cnx.close()
        return result

    @staticmethod
    def getPeso(nodo1, nodo2):
        result = 0
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)
        query = """select SUM(s.duration) as sum1, SUM(s2.duration) as sum2  from sighting s , sighting s2  
                        where s.state =%s and s2.state=%s """
        cursor.execute(query, (nodo1, nodo2,))
        for row in cursor:
            result = row["sum1"]+row["sum2"]
        cursor.close()
        cnx.close()
        return result





