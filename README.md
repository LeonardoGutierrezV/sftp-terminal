# SFTP Terminal

El proyecto se encuentra almacenado en el siguiente repertorio de github.

```bash
git remote add sftp https://github.com/LeonardoGutierrezV/sftp-terminal.git
git push -u sftp main
```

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

## Control de versiones

El manejo basico de las versiones del aplicativo se gestiona con los comandos basicos de git

```bash
# revisar el estatus del seguimiento
git status

# Agregar todos los archivos para seguimiento
git add.

# Guardar los cambios con un comentario de seguimientos
git commit -m "Comentario informativo para el seguimiento"
```

Manejo de ramas

```bash
# cambiar de rama "-c" indica que se va a crear la rama.
git switch -c nombreRama

# El resultado sera algo similar a esto.
~/proyectos/sftp-terminal (nombreRama)
$ 

# Para ver las ramas activas de nuestro repositorio
git branch -a

# El resultado sera algo similar a esto
$ git branch -a
  master
* nombreRama

# Para intregrar cambios es necesario regresar a la ramna que va a recibir los cambios recuerde agregar y guardar cambios
git switch master
# esto actualkizara el nombre de la rama activa y lucira de este modo:
 ~/proyectos/sftp-terminal (master)

 # Podemos validar la rama activa
$ git branch -a
* master
  nombreRama

# Aplicar los cambios
git merge nombreRama
# Arijara un mensaje como el siguiente
Updating 5d97c71..786fa0b
Fast-forward
 README.md | 40 +++++++++++++++++++++++++++++++++++++++-
 1 file changed, 39 insertions(+), 1 deletion(-)
```

