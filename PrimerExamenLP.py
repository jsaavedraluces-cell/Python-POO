#Examen Justing Antonio Saavedra Luces
#Pregunta1
class Pasajero:
    RUTAS_VALIDAS = ["Iquitos-Nauta", "Iquitos-Yurimaguas", "Iquitos-Pucallpa", "Iquitos-Sta. Rosa"]
    
    def __init__(self,dni,nombre_completo,edad,peso_equipaje,ruta):
        self.__dni = None
        self.__nombre_completo = None
        self.__edad = None
        self.__peso_equipaje = None
        self.__ruta = None
        self.dni = dni
        self.nombre_completo = nombre_completo
        self.edad = edad
        self.peso_equipaje = peso_equipaje
        self.ruta = ruta
    @property
    def dni(self):
        return self.__dni
    
    @dni.setter
    def dni(self,valor):
        if not isinstance(valor,str) or len(valor) != 8 or not valor.isdigit():
            raise ValueError("DNI: debe ser una cadena de exactamente 8 dígitos numéricos")
        self.__dni = valor
    @property
    def nombre_completo(self):
        return self.__nombre_completo
    @nombre_completo.setter
    def nombre_completo(self,valor):
        if not isinstance(valor,str) or len(valor.strip()) < 5:
            raise ValueError("Nombre completo: debe tener mínimo 5 caracteres")
        self.__nombre_completo = valor.strip().title() 
    @property
    def edad(self):
        return self.__edad
    @edad.setter
    def edad(self,valor):
        if not isinstance(valor,int) or valor < 0 or valor > 120:
            raise ValueError("La edad debe ser en el rago de 0 a 120 años")
        self.__edad =valor     
    @property 
    def peso_equipaje(self):
        return self.__peso_equipaje
    @peso_equipaje.setter
    def peso_equipaje(self,valor):
        if not isinstance(valor,(int,float)) or valor < 0 or valor > 25:
            raise ValueError("El peso debe ser en el rango de 0 a 25kg")
        self.__peso_equipaje = valor
    @property
    def ruta(self):
        return self.__ruta
    @ruta.setter
    def ruta(self,valor):
        if valor not in self.RUTAS_VALIDAS:
            raise ValueError(f"Ruta invalida. Porfavor consultar nuestras rutas disponibles. Rutas Disponibles: {self.RUTAS_VALIDAS}")
        self.__ruta = valor

    @property
    def categoria_edad(self):
        if self.edad < 12:
            return "Niño"
        if self.edad <= 17:
            return "Adolescente"
        if self.edad <= 59:
            return "Adulto"
        return "Adulto mayor"

    @property
    def tarifa_base(self):
        if self.ruta == "Iquitos-Nauta":
            return 25
        if self.ruta == "Iquitos-Sta. Rosa":
            return 80
        if self.ruta == "Iquitos-Yurimaguas":
            return 120
        if self.ruta == "Iquitos-Pucallpa":
            return 180
        return 0

    @property
    def recargo_equipaje(self):
        exceso = self.peso_equipaje - 25
        return exceso * 2 if exceso > 0 else 0

    @property
    def tarifa_total(self):
        base = self.tarifa_base
        if self.categoria_edad in ("Niño", "Adulto mayor"):
            base *= 0.5
        return base + self.recargo_equipaje

    def __str__(self):
        return (f"=== BOLETA DE PASAJERO ===\n"
                f"DNI: {self.dni}\n"
                f"Nombre Completo: {self.nombre_completo}\n"
                f"Edad: {self.edad} años (Categoría: {self.categoria_edad})\n"
                f"Peso Equipaje: {self.peso_equipaje} kg\n"
                f"Ruta: {self.ruta}\n"
                f"--- DESGLOSE DE TARIFA ---\n"
                f"Tarifa Base: S/. {self.tarifa_base:.2f}\n"
                f"Recargo Equipaje: S/. {self.recargo_equipaje:.2f}\n"
                f"Tarifa Total: S/. {self.tarifa_total:.2f}")

#Prueba del codigo 2 personas un niño y un adulto

if __name__ == "__main__":
    
    pasajero = Pasajero("61047689", "Juan Pérez García", 10, 20, "Iquitos-Nauta")
    print(pasajero)
    
  
if __name__ == "__main__":
    
        pasajero1 = Pasajero("84739046", "Juan García López", 35, 20.5, "Iquitos-Nauta")
        print(pasajero1)
        