# Use a lightweight official Python image
FROM python:3.9-slim

# Set the working directory inside the container
WORKDIR /app

# Copy the requirements file first to leverage Docker cache
COPY requirements.txt .

# Install the Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY exporter.py .

# Expose the port the application runs on
EXPOSE 9001

# The command to run when the container starts
CMD ["python", "exporter.py"]