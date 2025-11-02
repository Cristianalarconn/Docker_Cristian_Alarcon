# Imagen de la version que uso de python
FROM python:3.9-slim

# Crear la carpeta dentro del contenedor
WORKDIR /app

# Copiar el archivo de la aplicación a esa carpeta
COPY ejemplo.py .

# Ejecutar el ejemplo 
CMD ["python", "ejemplo.py"]
