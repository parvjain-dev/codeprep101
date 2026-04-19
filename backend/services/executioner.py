import subprocess
import time
import os

class Executioner:
    def __init__(self, image_name="evaluator-image"):
        self.image = image_name
        self.time_limit = 2.0  # Seconds
        self.memory_limit = "128m"

    def execute(self, code: str, input_str: str):
        """Runs the code in Docker and returns (stdout, stderr, duration)"""
        # We use a heredoc to pass code and input into the container
        # This avoids mounting files for the MVP to keep it simple
        docker_cmd = [
            "docker", "run", "--rm", "-i",
            f"--memory={self.memory_limit}",
            self.image, "python", "-c", code, input_str
        ]
        
        start_time = time.perf_counter()
        try:
            proc = subprocess.run(
                docker_cmd,
                input=input_str, # Pass test case input here
                capture_output=True,
                text=True,
                timeout=self.time_limit
            )
            duration = time.perf_counter() - start_time
            return proc.stdout.strip(), proc.stderr.strip(), duration
        except subprocess.TimeoutExpired:
            return None, "TIMEOUT", self.time_limit

    def calculate_damage(self, duration_small, duration_large, ratio_threshold=100):
        """
        Detects O(N^2) on O(N) problems. 
        If large input is 100x bigger than small input, 
        time should be ~100x (Linear). If it's ~10,000x, it's Quadratic.
        """
        growth_ratio = duration_large / duration_small
        if growth_ratio > ratio_threshold:
            return 20  # "Dull Blade" Penalty (HP)
        return 0