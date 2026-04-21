# SFTP Terminal

## Creación del proyecto

```bash
# Crear el entorno virtual del proyecto.
python -m venv sftp-terminal

# Acceder al directorio de trabajo.
$ cd sftp-terminal
```

Procedemos a inicializar el enotno de git para el control de versiones

```bash
git init

# El resultado de la inicialización sera algo similar a esto
~/proyectos/sftp-terminal (master)
```

Para garantizar que la instalación de las dependencias y paquetes necesaris para el desarrollo de nuestro proyecto se encontraran aisladas en el entorno sera necesario activar el entorno virtual.
El entorno virtual debe activarse desde la carpeta raiz.
```bash
source Scripts/activate

#El resultado sera algo similar a esto
(sftp-terminal) 
~/proyectos/sftp-terminal (master)
```
Se crea el directorio para almacenar el codigo fuente.

```bash
mkdir src
```