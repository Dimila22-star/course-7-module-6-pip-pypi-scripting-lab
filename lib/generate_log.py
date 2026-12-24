from datetime import datetime

def generate_log(data):
    if not isinstance(data, list):
        raise ValueError("data must be a list")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"
    with open(filename, "w") as log_file:
        for entry in data:
            log_file.write(f"{entry}\n")

    print(f"Log written to {filename}")
    return filename
