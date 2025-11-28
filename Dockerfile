# Dockerfile for the Sports News Application

FROM python:3.12-slim

# Make Python behave nicely in containers
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
# Tell Django settings to use the Docker database config (SQLite)
ENV USE_DOCKER=1

# Work directory inside the container
WORKDIR /app

# System dependencies needed by MariaDB/MySQL drivers
# (even though Docker uses SQLite, these are required by the wheel builds)
RUN apt-get update && apt-get install -y \
    build-essential \
    pkg-config \
    libmariadb3 \
    libmariadb-dev \
    default-libmysqlclient-dev \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

# Copy the project code into the image
COPY . /app/

# Run migrations for the SQLite database inside the container
RUN python manage.py migrate --noinput

# Expose port 8000
EXPOSE 8000

# Start the Django development server in the container
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
