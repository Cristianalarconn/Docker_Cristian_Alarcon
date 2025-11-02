<div align="center">


# Informe Docker y ejemplo con python


### Cristian Alarcon 
### 2025 
 

---

![Docker Logo](https://www.docker.com/wp-content/uploads/2022/03/vertical-logo-monochromatic.png)

</div>

---

## Descripción General
Resumen de Conceptos basicos de Docker , Informacion, comandos y un Ejemplo practico utilizando Dockerfile para la creacion de la imagen

## Estructura de mi Repositorio
- ejemplo.py
- Dockerfile
- README.md
---

# Que es Docker

Docker es una plataforma abierta para desarrollar enviar y ejecutar aplicaciones  
Permite separar las aplicaciones de la infraestructura lo que facilita la entrega rapida de software

---

## La plataforma Docker

Docker nos da la capacidad de empaquetar y ejecutar una aplicacion en un entorno aislado llamado contenedor  
Esta separacion y seguridad permiten ejecutar multiples contenedores simultaneamente en un mismo host  
Cada contenedor es ligero y contiene todo lo necesario para ejecutar la aplicacion sin depender de lo que este instalado en el host

---

## Para que puedo usar Docker

Algunos de los usos mas representativos de Docker son  

- Entregar aplicaciones de forma rapida y consistente usando entornos estandarizados y contenedores locales  
- Escalar y desplegar en produccion sin depender de configuraciones especificas del sistema  
- Ejecutar mas cargas de trabajo en el mismo hardware gracias al aislamiento y la eficiencia de los contenedores

---

## Arquitectura basica

Docker comprende varios componentes  

- **Docker Daemon (dockerd)** servicio que gestiona los contenedores imagenes redes y volumenes  
- **Docker Client (docker)** la interfaz de linea de comandos con la que interactuo  
- **Registries e imagenes** repositorios donde se almacenan imagenes de contenedor que luego puedo desplegar  
- **Objetos Docker** contenedores imagenes volumenes y redes

---


# Resumen conceptos video 1

### Contenedores  
Son una forma de empaquetar mis aplicaciones y las dependencias necesarias incluyendo archivos de configuracion como mi HTML o cualquier tecnologia con la que haya trabajado  

### Contenedores portables  
Significa que son faciles de compartir entre desarrolladores  

### Repositorios para contenedores  

**Privados** usados dentro de organizaciones o equipos cerrados  
**Publicos** por ejemplo Docker Hub donde puedo encontrar aplicaciones como PostgreSQL o Node.js  

---

### Imagen  
Es un paquete inmutable no puede cambiar una vez creado  

Se compone de capas o layers  
Cada instruccion en el Dockerfile como FROM COPY RUN crea una nueva capa  

Estas capas se almacenan en cache lo que hace que la construccion sea mas rapida la proxima vez  

Sirve como modelo para crear contenedores que son instancias en ejecucion de esa imagen  

---

### Volumenes  
Un volumen es una carpeta especial que uso para guardar datos fuera del contenedor de forma que no se pierdan cuando el contenedor se elimina  

Normalmente cuando elimino un contenedor con docker rm todo lo que estaba dentro desaparece incluyendo archivos bases de datos y configuraciones  

Los volumenes permiten guardar los datos de forma persistente  
Se almacenan en el sistema fuera del contenedor y pueden compartirse entre varios contenedores

---

# Resumen conceptos video #2
 
## Comandos basicos de Docker

| Comando | Descripcion |
|----------|--------------|
| `docker version` | Muestra la version instalada de Docker. |
| `docker info` | Muestra informacion general del sistema Docker. |
| `docker ps` | Lista los contenedores que estan en ejecucion. |
| `docker ps -a` | Muestra todos los contenedores, incluso los detenidos. |
| `docker images` | Lista todas las imagenes disponibles en el sistema. |
| `docker pull imagen` | Descarga una imagen desde Docker Hub. |
| `docker run imagen` | Crea y ejecuta un contenedor basado en una imagen. |
| `docker run -d imagen` | Ejecuta un contenedor en segundo plano (modo detach). |
| `docker run -p <puerto_host>:<puerto_contenedor> <imagen>` | Asigna un puerto del contenedor al host. |
| `docker restart <contenedor>` | Reinicia un contenedor. |
| `docker rm <contenedor>` | Elimina un contenedor. |
| `docker rmi <imagen>` | Elimina una imagen. |
| `docker build -t <nombre_imagen> .` | Construye una nueva imagen a partir de un Dockerfile. |
| `docker compose up` | Levanta todos los servicios definidos en docker-compose.yml. |

---

## Docker Compose  

Cuando tengo varios contenedores que deben funcionar juntos (por ejemplo, una API y una base de datos), uso **Docker Compose**.  
Me permite definir todos los servicios en un solo archivo `docker-compose.yml` y levantarlos con un solo comando:  

```bash
docker-compose up
```



# Ventajas de Docker

## 1. Portabilidad total
Una aplicación en Docker corre igual en cualquier lugar:
- En un PC
- En un servidor Linux
- En la nube
- O en otro sistema operativo

Esto es posible porque todo el entorno está dentro del contenedor, incluyendo sistema, dependencias y librerias.

Ejemplo:
Si mi aplicación funciona en mi contenedor local, funcionará igual en producción.

## 2. Despliegue rapido y reproducible
Con Docker puedes crear y desplegar entornos en segundos. Solo necesitas ejecutar:
```bash
docker run imagen
```
## 3. Aislamiento entre aplicaciones

- Cada contenedor tiene su propio entorno:

- Dependencias

- Puertos

- Variables de entorno

- Esto evita conflictos de versiones entre aplicaciones.

## 4. Persistencia de datos (Volumenes)

Los volumenes permiten guardar datos fuera del contenedor, asegurando que no se pierdan al eliminarlo.

## 5. Eficiencia de recursos

A diferencia de las máquinas virtuales, Docker no necesita un sistema operativo completo por contenedor.
Comparte el kernel del host, lo que lo hace mas liviano y rapido.
Puedes ejecutar varios contenedores con pocos recursos.

## 6. Facilita el trabajo en equipo

Cada desarrollador puede usar el mismo Dockerfile y tener el mismo entorno, evitando errores de configuración.

---
---

# Ejemplo Que realice con Docker

es un pequeño ejemplo para entender como crear una imagen de Docker a partir de un saludo con hora en **Python**.  
El programa pide tu nombre y te saluda con la hora  

>Dentro del repositorio se encuentra el archivo .py y el Dockerfile para la construccion de la imagen,por si acaso comandos para la construccion de la imagen y correr el contenedor, it 


>-it para poder capturar con la entrada,no funciona solo con run

```bash
docker build -t ejemplo-docker .
docker run -it ejemplo-docker
```

---

## Recursos de Informacion

- Documentacion oficial de Docker: [https://docs.docker.com/](https://docs.docker.com/)
- Aprende Docker ahora curso completo gratis desde cero [https://youtu.be/4Dko5W96WHg](https://youtu.be/4Dko5W96WHg)
- DOCKER De NOVATO a PRO CURSO COMPLETO EN ESPAÑOL [https://youtu.be/CV_Uf3Dq-EU?si=4rgGdJNY-kG-Sy9I](https://youtu.be/CV_Uf3Dq-EU?si=4rgGdJNY-kG-Sy9I)
- Guía rapida de comandos Docker: [https://docs.docker.com/get-started/docker_cheatsheet.pdf](https://docs.docker.com/get-started/docker_cheatsheet.pdf)

---