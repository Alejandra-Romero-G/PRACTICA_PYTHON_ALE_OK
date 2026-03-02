from services import servicetestplantilla as serv

print("Bienvenido a Plantilla")
#Creamos la clase del servicio
servicio = serv.ServicePlantilla()


print("---------------------Plantilla---------------------")
lista = servicio.getListaPlantilla()
for plant in lista:
    print(f"{plant.idHospital} | {plant.idSala} | {plant.idEmpleado} | {plant.apellido} | {plant.funcion} | {plant.turno}| {plant.salario}")
print("---------------------------------------------------")