# frontend/Dockerfile
FROM node:20-alpine

WORKDIR /app

# Copiamos los archivos de configuración de paquetes
COPY package*.json ./

# Instalamos dependencias
RUN npm install

# Copiamos el resto del código del frontend
COPY . .

# Exponemos el puerto por defecto de Vite
EXPOSE 5173

# Corremos Vite especificando el host para que Docker pueda mapear el puerto correctamente
CMD ["npm", "run", "dev", "--", "--host"]