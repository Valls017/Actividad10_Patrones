from abc import ABC, abstractmethod

class DispositivoSmart(ABC):
    def __init__(self, id_dispositivo):
        self.id = id_dispositivo

    @abstractmethod
    def encender(self): pass

    @abstractmethod
    def apagar(self): pass

    @abstractmethod
    def get_estado(self): pass

class FocoInteligente(DispositivoSmart):
    def __init__(self, id_dispositivo):
        super().__init__(id_dispositivo)
        self.brillo = 0
    
    def encender(self):
        self.brillo = 100
        print(f"El foco {self.id} esta iluminando al {self.brillo}")

    def apagar(self):
        self.brillo = 0
        print(f"El foco {self.id} se apago")

    def get_estado(self):
        if self.brillo > 0:
            return "ENCENDIDO"
        else:
            return "APAGADO"

class AireAcondicionado(DispositivoSmart):
    def __init__(self, id_dispositivo):
        super().__init__(id_dispositivo)
        self.activo = False
        self.temp = 24

    def encender(self):
        self.activo = True
        print(f"Aire {self.id} enfriando a {self.temp} grados")

    def apagar(self):
        self.activo = False
        print(f"Aire {self.id} en reposo")

    def get_estado(self):
        if self.activo:
            return f"CLIMATIZANDO a {self.temp}"
        else:
            return "STANDBY"

class FabricaDispositivos(ABC):
    @abstractmethod
    def crear_dispositivo(self, id_dispositivo): pass

class FabricaFocos(FabricaDispositivos):
    def crear_dispositivo(self, id_dispositivo):
        return FocoInteligente(id_dispositivo)

class FabricaAires(FabricaDispositivos):
    def crear_dispositivo(self, id_dispositivo):
        return AireAcondicionado(id_dispositivo)

class ILogger(ABC):
    @abstractmethod
    def registrar(self, mensaje): pass

class SistemaAuditoriaViejo:
    def write_log_xml_format(self, codigo_hash, texto):
        print(f"log guardado en sistema viejo: code {codigo_hash} msg {texto}")

class AdaptadorLogger(ILogger):
    def __init__(self, sistema_viejo):
        self.sistema_viejo = sistema_viejo

    def registrar(self, mensaje):
        codigo_simple = str(hash(mensaje))[:4] 
        self.sistema_viejo.write_log_xml_format(codigo_simple, mensaje)

class Observador(ABC):
    @abstractmethod
    def actualizar(self, dispositivo_id, nuevo_estado): pass

class AppUsuario(Observador):
    def __init__(self, nombre_usuario):
        self.nombre = nombre_usuario

    def actualizar(self, dispositivo_id, nuevo_estado):
        print(f"Notificacion app {self.nombre}: el {dispositivo_id} cambio a {nuevo_estado}")

class HubCentral:
    def __init__(self, logger):
        self._suscriptores = []
        self.logger = logger 

    def suscribir(self, observador):
        self._suscriptores.append(observador)

    def notificar(self, id_disp, estado):
        for sub in self._suscriptores:
            sub.actualizar(id_disp, estado)

    def cambiar_estado(self, dispositivo, accion_encender):
        if accion_encender:
            dispositivo.encender()
        else:
            dispositivo.apagar()
        
        estado_actual = dispositivo.get_estado()

        self.notificar(dispositivo.id, estado_actual)

        self.logger.registrar(f"Dispositivo {dispositivo.id} cambio a {estado_actual}")

if __name__ == "__main__":
    print("Iniciando sistema smart home")

    fabrica_luz = FabricaFocos()
    fabrica_aire = FabricaAires()

    luz_sala = fabrica_luz.crear_dispositivo("LUZ SALA")
    aire_cuarto = fabrica_aire.crear_dispositivo("AIRE CUARTO")

    sistema_viejo = SistemaAuditoriaViejo()
    logger_adaptado = AdaptadorLogger(sistema_viejo)

    mi_hub = HubCentral(logger_adaptado)
    
    app_papa = AppUsuario("Papa")
    app_hija = AppUsuario("Hija")

    mi_hub.suscribir(app_papa)
    mi_hub.suscribir(app_hija)

    print("")
    print("Evento 1 llegando a casa")
    mi_hub.cambiar_estado(luz_sala, True)

    print("")
    print("Evento 2 hace calor")
    mi_hub.cambiar_estado(aire_cuarto, True)

    print("")
    print("Evento 3 salir de casa")
    mi_hub.cambiar_estado(luz_sala, False)