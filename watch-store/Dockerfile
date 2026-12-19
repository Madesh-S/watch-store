# Start from a lightweight official Python 3.12 Linux image
FROM python:3.12-slim

# Set /app as the working directory inside the container
WORKDIR /app

# Copy requirements first so Docker can cache installed packages
COPY requirements.txt .
# Install Flask and Gunicorn without keeping extra pip cache
RUN pip install --no-cache-dir -r requirements.txt

# Copy your Python backend code into /app
COPY app.py .
# Copy the HTML templates folder into /app/templates
COPY templates/ templates/

# Environment variable telling app.py where to store the database
ENV DB_PATH=/data/bookings.db
# Document that the app listens on port 5000
EXPOSE 5000

# Start Gunicorn with 2 worker processes serving "app" from app.py
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "app:app"]
