# Use Python 3.12 slim image
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Copy all files to container
COPY . .

# Install dependencies
RUN pip install --no-cache-dir flask requests

# Expose port
EXPOSE 2000

# Run the app
CMD ["python", "app.py"]
