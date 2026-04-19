import subprocess

def run_smoke_test():
    # Attempt to run a simple 'print' inside your new image
    code_to_run = "print('The Forge is Active')"
    
    # We pass the code as a string to the 'python' command inside the container
    cmd = [
        "docker", "run", "--rm", 
        "evaluator-image", 
        "python", "-c", code_to_run
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=5)
        print(f"STDOUT: {result.stdout.strip()}")
        if "The Forge is Active" in result.stdout:
            print("✅ Bridge Confirmed: Backend can talk to Docker.")
    except Exception as e:
        print(f"❌ Bridge Failed: {e}")

if __name__ == "__main__":
    run_smoke_test()