# 1. Use the official Node.js image
FROM node:22-alpine

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Copy package files and install dependencies
COPY package*.json ./
RUN npm install

# 4. Copy the rest of the application
COPY . .

# 5. Expose the port your app runs on
EXPOSE 3000

# 6. Command to start the app
CMD ["npm", "start"]
