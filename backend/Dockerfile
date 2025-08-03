# 1. Use official Python image
FROM python:3.11.8-slim-bookworm

# Ensure all system packages are up to date
RUN apt-get update && apt-get upgrade -y && rm -rf /var/lib/apt/lists/*

# 2. Set working directory inside the container
WORKDIR /app

# 3. Copy dependency file and install packages
COPY requirements.txt .
RUN apt-get update && apt-get upgrade -y && apt-get install -y --no-install-recommends gcc \
	&& pip install --no-cache-dir -r requirements.txt \
	&& apt-get purge -y --auto-remove gcc \
	&& rm -rf /var/lib/apt/lists/*


# 4. Copy the entire app code
COPY . .

# 5. Expose the Flask port
EXPOSE 8000

# 6. Run the app
CMD ["python", "app.py"]

# Frontend image
docker tag nodejs-frontend komaltaunk22/nodejs-frontend:latest

# Backend image
docker tag flask-backend komaltaunk22/flask-backend:latest
