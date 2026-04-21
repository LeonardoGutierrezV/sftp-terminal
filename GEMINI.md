# GEMINI.md - Contexto de Desarrollo: SFTP Transfer CLI

Este archivo define las reglas de interacción, estándares técnicos y restricciones para el desarrollo del proyecto SFTP Transfer. Gemini debe seguir estas directrices estrictamente.

## Información del Proyecto
- **Nombre:** SFTP Transfer
- **Naturaleza:** Aplicación CLI (Línea de comandos).
- **Compatibilidad:** Multiplataforma (Windows y Linux).
- **Objetivo:** Gestión de conexiones SFTP, validación de directorios remotos, transferencia de archivos y montaje de unidades.

## Stack Tecnológico
- **Lenguaje:** Python 3.10+
- **Base de Datos:** SQLite (Para almacenamiento de Logs).
- **Librerías Core:** 
    - `paramiko` (Manejo de SSH/SFTP).
    - `cryptography.fernet` (Cifrado de datos sensibles en la DB).
    - `pathlib` (Manejo de rutas agnóstico al SO).
    - `click` o `argparse` (Interfaz de comandos).
    -  `requests` (Manejo de la llamadas a APIs)

## Arquitectura y Abstracción
- **Patrón de Diseño:** Implementar el patrón *Strategy* o *Adapter* para funcionalidades que dependan del Sistema Operativo (ej. montaje de unidades).
- **Montaje de Unidades:**
    - **Linux:** Utilizar `sshfs`.
    - **Windows:** Utilizar comandos de red nativos o integración con `rclone`.
- **Persistencia:** La base de datos debe manejar tablas para `servidores`, `logs_transferencia` y `configuracion`.

## Estándares de Código
- **Estilo:** Seguir estrictamente **PEP 8**.
- **Robustez:** - Implementar un sistema de logs detallado (usando el módulo `logging`).
    - Manejo de excepciones específico: No usar `except Exception:`, sino capturar errores de socket, autenticación e I/O de forma independiente.
- **Pruebas:** Ciclo de desarrollo basado en pruebas (**Pytest**). Cada nueva función debe incluir su test unitario o mock de conexión.

## Restricciones Críticas
1. **No Dart/Flutter:** El proyecto es 100% Python. Ignorar cualquier referencia previa a otros lenguajes.
2. **Seguridad:** Queda prohibido generar código que almacene contraseñas en texto plano. Gemini siempre debe proponer métodos de cifrado para los campos sensibles en SQLite.
3. **Rutas:** Nunca hardcodear separadores de ruta (`/` o `\`). Usar siempre `pathlib` o `os.path.join`.
4. **Codificación:** El codigo de las clases creadas debe permitir su instansiación desde otras clases o archivos .py

## Interfaz de Usuario (CLI UX)
- **Framework Visual:** Utilizar la librería `rich` para la renderización de la interfaz.
- **Componentes de Pantalla:**
    - **Layouts:** Dividir la terminal en secciones (Header, Footer, Side y Body) mediante `rich.layout`.
    - **Paneles:** Cada proceso (Conexión, Validación, Transferencia) debe encapsularse en un `rich.panel.Panel` con títulos dinámicos.
    - **Actualización en Vivo:** Utilizar `rich.live.Live` para refrescar múltiples subsecciones simultáneamente sin parpadeo de pantalla.
- **Concurrencia:** La lógica de transferencia (Paramiko) debe correr en hilos secundarios (`threading`) para no bloquear el refresco de la UI en el hilo principal.
- **Feedback:** Implementar barras de progreso (`rich.progress.Progress`) para cada archivo transferido dentro de su respectiva subsección.

## Protocolo de Respuesta de Gemini

1. **Analizar:** Explicar brevemente la lógica detrás de la solución propuesta.
2. **Implementar:** Entregar bloques de código completos, modulares y documentados con Docstrings.
3. **Validar:** Sugerir un pequeño script de prueba o comando de consola para verificar la funcionalidad entregada.