# Step 1: Base image
FROM python:3.11-slim

# Step 2: Working directory inside container
WORKDIR /app

# Step 3: Copy project files
COPY vector_clock.py server.py requirements.txt ./

# Step 4: Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Step 5: Expose Flask port
EXPOSE 8080

# Step 6: Run Flask server
CMD ["python", "server.py"]