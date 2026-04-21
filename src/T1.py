import requests
import json

class T1:
    """
    Clase para recuperar parámetros de configuración desde una API de Google Apps Script.
    """
    URL = "https://script.google.com/macros/s/AKfycbyiqaYpnQjAqtHVZ2-eADtKa6pmMY9Odo3LrxldQQANxZRmLHfyrm51YnYCRm8zrhY5/exec?spreadsheetId=1j9PgKOacvJen9DnAz8Y9rD7FdSQByPiElhtMaFNXimc&sheetName=SFTP&control=Tenneco"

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
        try:
            response = requests.get(self.URL, timeout=10)
            response.raise_for_status()
            data = response.json()

            if "sftp" in data and len(data["sftp"]) > 0:
                config = data["sftp"][0]
                
                self.CONTROL = str(config.get("CONTROL", ""))
                self.TIMER = int(config.get("TIMER", 0))
                self.EXTENCION = str(config.get("EXTENCION", ""))
                self.NWD_IP = str(config.get("NWD_IP", ""))
                self.NWD_PATH = str(config.get("NWD_PATH", ""))
                self.NWD_USER = str(config.get("NWD_USER", ""))
                self.NWD_PASS = str(config.get("NWD_PASS", ""))
                self.NWD_DRIVE = str(config.get("NWD_DRIVE", ""))
                self.SFTP_HOST = str(config.get("SFTP_HOST", ""))
                self.SFTP_PORT = int(config.get("SFTP_PORT", 0))
                self.SFTP_USER = str(config.get("SFTP_USER", ""))
                self.SFTP_PASS = str(config.get("SFTP_PASS", ""))
                self.SFTP_RDIR = str(config.get("SFTP_RDIR", ""))
                
                self.Autorizado = True
            else:
                self.Autorizado = False
        except Exception as e:
            print(f"Error al cargar la configuración: {e}")
            self.Autorizado = False

    def __repr__(self):
        return (f"<T1(Autorizado={self.Autorizado}, CONTROL='{self.CONTROL}', "
                f"SFTP_HOST='{self.SFTP_HOST}', SFTP_PORT={self.SFTP_PORT})>")

if __name__ == "__main__":
    # Ejemplo de instanciación e implementación
    print("Iniciando carga de configuración...")
    config_t1 = T1()
    
    if config_t1.Autorizado:
        print("Configuración cargada exitosamente:")
        print(config_t1)
    else:
        print("No se pudo cargar la configuración o no está autorizado.")
