import oracledb
from models import plantillatest

class ServicePlantilla:
    def __init__(self):
        self.connection = oracledb.connect(user="system", password="oracle"
                              , dsn="localhost/FREEPDB1")

    def getListaPlantilla(self):
        cursor = self.connection.cursor()
        sql = "select * from PLANTILLA"
        cursor.execute(sql)
        listaPlantilla = []
        for row in cursor:
            pl = plantillatest.Plantilla()
            pl.idHospital = row[0]
            pl.idSala = row[1]
            pl.idEmpleado = row[2]
            pl.apellido = row[3]
            pl.funcion = row[4]
            pl.turno = row[5]
            pl.salario = row[6]
            listaPlantilla.append(pl)
        cursor.close()
        return listaPlantilla
        