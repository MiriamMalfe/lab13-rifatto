from database.DB_connect import DBConnect
from model.driver import Driver
from model.result import Result


class DAO():
    def __init__(self):
        pass

    @staticmethod
    def getAnno():
        db = DBConnect.get_connection()
        cursor = db.cursor(dictionary=True)
        query = """SELECT year FROM seasons"""
        anni = []
        cursor.execute(query)
        for c in cursor:
            anni.append(c["year"])
        db.close()
        cursor.close()
        return anni

    @staticmethod
    def getGareAnno(anno):
        db = DBConnect.get_connection()
        cursor = db.cursor(dictionary=True)
        query="""SELECT raceId FROM races WHERE year = %s"""
        listaRacesId=[]
        cursor.execute(query, (anno, ))
        for c in cursor:
            listaRacesId.append(c["raceId"])
        db.close()
        cursor.close()
        return listaRacesId

    @staticmethod
    def getResult():
        db = DBConnect.get_connection()
        cursor = db.cursor(dictionary=True)
        query = """SELECT * FROM results"""
        listaResult=[]
        cursor.execute(query)
        for c in cursor:
            listaResult.append(Result(**c))

        db.close()
        cursor.close()
        return listaResult

    @staticmethod
    def getPiloti():
        db = DBConnect.get_connection()
        cursor = db.cursor(dictionary=True)
        query = """SELECT * FROM drivers"""
        listaPiloti=[]
        cursor.execute(query)
        for c in cursor:
            listaPiloti.append(Driver(**c))
        db.close()
        cursor.close()
        return listaPiloti

    @staticmethod
    def getRisAnno(anno):
        db = DBConnect.get_connection()
        cursor = db.cursor(dictionary=True)
        query = """SELECT resultId, r.raceId, driverId, constructorId, number, grid, position, positionText,
                    positionOrder, points, laps, r.time, milliseconds, fastestLap, rank, fastestLapTime, fastestLapSpeed, statusId
                    FROM results r, races ra 
                    WHERE r.raceId = ra.raceId AND ra.year=%s AND r.position IS NOT NULL"""
        risAnno=[]
        cursor.execute(query, (anno, ))
        for c in cursor:
            risAnno.append(Result(**c))
        db.close()
        cursor.close()
        return risAnno