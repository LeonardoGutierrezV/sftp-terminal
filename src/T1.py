import requests
import logging

# Configuración de logs
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class T1:
    """
    Clase de configuración T1 para recuperar parámetros desde una API de Google Apps Script.
    """
    def __init__(self):
        self.CONTROL = ""
        self.TIMER = 0
        self.EXTENCION = ""
        self.NWD_IP = ""
        self.NWD_PATH = ""
        self.NWD_USER = ""
        self.NWD_PASS = ""
        self.NWD_DRIVE = ""
        self.SFTP_HOST = ""
        self.SFTP_PORT = 0
        self.SFTP_USER = ""
        self.SFTP_PASS = ""
        self.SFTP_RDIR = ""
        self.Autorizado = False
        
        self._load_config()

    def _load_config(self):
        url = "https://script.google.com/macros/s/AKfycbyiqaYpnQjAqtHVZ2-eADtKa6pmMY9Odo3LrxldQQANxZRmLHfyrm51YnYCRm8zrhY5/exec?spreadsheetId=1j9PgKOacvJen9DnAz8Y9rD7FdSQByPiElhtMaFNXimc&sheetName=SFTP&control=Tenneco"
        
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            sftp_list = data.get("sftp", [])
            if sftp_list and len(sftp_list) > 0:
                item = sftp_list[0]
                self.CONTROL = str(item.get("Control", ""))
                self.TIMER = int(item.get("Timer", 0))
                self.EXTENCION = str(item.get("Extencion", ""))
                self.NWD_IP = str(item.get("nwd_ip", ""))
                self.NWD_PATH = str(item.get("nwd_path", ""))
                self.NWD_USER = str(item.get("nwd_user", ""))
                self.NWD_PASS = str(item.get("nwd_pass", ""))
                self.NWD_DRIVE = str(item.get("nwd_drive", ""))
                self.SFTP_HOST = str(item.get("sftp_host", ""))
                self.SFTP_PORT = int(item.get("sftp_port", 0))
                self.SFTP_USER = str(item.get("sftp_user", ""))
                self.SFTP_PASS = str(item.get("sftp_pass", ""))
                self.SFTP_RDIR = str(item.get("sftp_rdir", ""))
                self.Autorizado = True
                logger.info("Configuración cargada exitosamente para CONTROL: %s", self.CONTROL)
            else:
                self.Autorizado = False
                logger.warning("No se encontraron datos en la lista 'sftp'.")
                
        except Exception as e:
            self.Autorizado = False
            logger.error("Error al cargar la configuración: %s", str(e))

    def __repr__(self):
        return (f"T1(CONTROL='{self.CONTROL}', TIMER={self.TIMER}, EXTENCION='{self.EXTENCION}', "
                f"NWD_IP='{self.NWD_IP}', SFTP_HOST='{self.SFTP_HOST}', SFTP_PORT={self.SFTP_PORT}, "
                f"Autorizado={self.Autorizado})")

if __name__ == "__main__":
    # Ejemplo de instanciación e implementación
    print("Iniciando prueba de instanciación de T1...")
    config = T1()
    print("Resultado de la carga:")
    print(config)
    
    if config.Autorizado:
        print("Acceso a propiedades individuales:")
        print(f"Host SFTP: {config.SFTP_HOST}")
        print(f"Puerto: {config.SFTP_PORT}")
    else:
        print("La configuración no pudo ser cargada o no está autorizada.")
