# Use a lightweight Python image
FROM python:3.10-slim

# Set a timeout limit and memory limit (handled by Docker run)
WORKDIR /sandbox

# Pre-install any necessary libraries (keep it minimal)
RUN pip install numpy  # Optional, for specific DSA tasks

# The entrypoint will be a script we pass in
CMD ["python", "solution.py"]