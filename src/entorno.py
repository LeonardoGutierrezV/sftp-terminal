import os
import sys
import platform
import socket
import subprocess
import asyncio
from datetime import datetime
from pathlib import Path

class Entorno:
    def __init__(self, script_path: str):
        self._aplicacion = script_path
        self._nombre = Path(script_path).stem
        self._id_so = 0
        self._sistema = "NoIdentificado"
        self._identificar_so()

    def _identificar_so(self):
        system = platform.system().lower()
        if "windows" in system:
            self._id_so = 1
            self._sistema = "Windows"
        elif "linux" in system:
            # Detectar ChromeOS
            if os.path.exists("/etc/lsb-release"):
                with open("/etc/lsb-release", "r") as f:
                    if "CHROMEOS" in f.read().upper():
                        self._id_so = 3
                        self._sistema = "ChromeOS"
                        return
            
            # Check for Crostini (ChromeOS Linux)
            if os.path.exists("/dev/kvm") and platform.release().endswith("-microsoft-standard-WSL2") is False:
                 # Esta es una heurística común, pero ChromeOS suele tener indicadores específicos.
                 pass
            
            self._id_so = 2
            self._sistema = "Linux"

    @property
    def sistema(self) -> str:
        return self._sistema

    @property
    def id_so(self) -> int:
        return self._id_so

    @property
    def host(self) -> str:
        return socket.gethostname()

    @property
    def aplicacion(self) -> str:
        return self._aplicacion

    @property
    def nombre(self) -> str:
        return self._nombre

    @property
    def width(self) -> int:
        try:
            return os.get_terminal_size().columns
        except OSError:
            return 80

    @property
    def height(self) -> int:
        try:
            return os.get_terminal_size().lines
        except OSError:
            return 24

    def sid(self) -> str:
        """Retorna un String con formato *YYMMDDHHmm"""
        return datetime.now().strftime("*%y%m%d%H%M")

    def sidc(self) -> str:
        """Retorna un String con formato *YYMMDDHHmmss"""
        return datetime.now().strftime("*%y%m%d%H%M%S")

    async def check_wmic(self) -> bool:
        """Devuelve True si el sistema es Windows y wmic es ejecutable."""
        if self._id_so != 1:
            return False
        try:
            process = await asyncio.create_subprocess_exec(
                "wmic", "/?", 
                stdout=asyncio.subprocess.PIPE, 
                stderr=asyncio.subprocess.PIPE
            )
            await process.communicate()
            return process.returncode == 0
        except Exception:
            return False

    async def get_serial(self) -> str:
        """Recupera el serial del equipo de forma asíncrona."""
        serial = "Unknown"
        if self._id_so == 1:
            # Windows
            try:
                process = await asyncio.create_subprocess_exec(
                    "wmic", "bios", "get", "serialnumber",
                    stdout=asyncio.subprocess.PIPE,
                    stderr=asyncio.subprocess.PIPE
                )
                stdout, _ = await process.communicate()
                lines = stdout.decode().splitlines()
                for line in lines:
                    if line.strip() and "SerialNumber" not in line:
                        serial = line.strip()
                        break
            except Exception:
                # Intentar UUID si falla wmic
                try:
                    process = await asyncio.create_subprocess_exec(
                        "powershell", "-Command", "Get-WmiObject -Class Win32_ComputerSystemProduct | Select-Object -ExpandProperty UUID",
                        stdout=asyncio.subprocess.PIPE,
                        stderr=asyncio.subprocess.PIPE
                    )
                    stdout, _ = await process.communicate()
                    serial = stdout.decode().strip()
                except Exception:
                    pass
        elif self._id_so in [2, 3]:
            # Linux / ChromeOS
            paths = ["/sys/class/dmi/id/product_uuid", "/var/lib/dbus/machine-id", "/etc/machine-id"]
            for path in paths:
                if os.path.exists(path):
                    try:
                        with open(path, "r") as f:
                            serial = f.read().strip()
                            break
                    except Exception:
                        continue
        return serial

if __name__ == "__main__":
    async def main():
        entorno = Entorno(sys.argv[0])
        serial = await entorno.get_serial()
        wmic_ok = await entorno.check_wmic()
        
        print(f"Propiedad sistema: {entorno.sistema}")
        print(f"Propiedad id_so: {entorno.id_so}")
        print(f"Propiedad host: {entorno.host}")
        print(f"Propiedad aplicacion: {entorno.aplicacion}")
        print(f"Propiedad nombre: {entorno.nombre}")
        print(f"Propiedad width: {entorno.width}")
        print(f"Propiedad height: {entorno.height}")
        print(f"Metodo sid: {entorno.sid()}")
        print(f"Metodo sidc: {entorno.sidc()}")
        print(f"Metodo check_wmic: {wmic_ok}")
        print(f"Metodo get_serial: {serial}")

    asyncio.run(main())
