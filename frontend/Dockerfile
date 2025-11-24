# Etapa 1: build
FROM node:18-alpine AS builder
WORKDIR /app

# Copiar package.json y package-lock.json
COPY package*.json ./

# Instalar dependencias
RUN npm install

# Copiar el resto del proyecto
COPY . .

# Etapa 2: desarrollo con Vite
FROM node:18-alpine
WORKDIR /app

# Copiar node_modules desde build
COPY --from=builder /app/node_modules ./node_modules
COPY --from=builder /app ./

# Exponer puerto de Vite
EXPOSE 5173

# Comando de desarrollo
CMD ["npm", "run", "dev", "--", "--host"]
