import socket
import threading    # Allows us to run multiple port probes simultaneously.
import time         # Allows us to add delays between port probes.
import collections  # Allows us to track timestamps of port probes for rate limiting.
import json         # Allows us to convert datas to json files
import csv          # Needed for csv export
import os           # Needed to extract file extension from filename
from datetime import datetime     # Allows us to extract and manipulate dates & time used in the filename/importing the class and not the full function
import argparse     # Allows us to create a user-friendly command-line interface (CLI)

print_lock = threading.Lock() # Only one thread can print at a time/protects console output
results_lock = threading.Lock() # Only one thread modifies results at a time/protects modification of the shared results list
results = []    # store scan results

# Controls how many port probes we send per second.
class RateLimiter:  
    def __init__(self, max_per_second):  # max_per_second = maximum probes allowed per second.
        self.max_per_second = max_per_second  # to store the maximum rate limit.
        self.lock = threading.Lock()  # Prevents multiple threads from checking the rate at the same time.
        self.timestamps = collections.deque()  # Stores the timestamps of recent probes like a queue.

    def wait(self):  # Called before each probe to enforce the rate limit.
        with self.lock:  # Only one thread can check the rate at a time.
            now = time.time()  # Get the current time in seconds.
            self.timestamps.append(now)  # Record this probe's timestamp.

            if len(self.timestamps) >= self.max_per_second:  # Remove the oldest timestamp from the queue if we have reached the rate limit.
                oldest = self.timestamps.popleft()  
                wait_time = 1.0 - (now - oldest)  # Calculate how long we need to wait.
                if wait_time > 0:  
                    time.sleep(wait_time)  # Pause the probe until the rate limit resets if we need to wait

# Handle the outputs of the scanning ports
def port_scan(target_host, port):
    status = "" # temporarily store the scan result for json export
    service_name = service_name_mapping(port)

    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(3)
        sock.connect((target_host, port))
        status = "open" 
        with print_lock: # Only one thread can print at a time. This prevents to mixing up all the outputs.
            print(f"Port {port} → {service_name} is open")

    except ConnectionRefusedError:
        status = "closed"
        with print_lock: 
            print(f"Port {port} → {service_name} is closed")

    except socket.timeout:
        status = "filtered"
        with print_lock: 
            print(f"Port {port} → {service_name} is filtered (timeout)")

    except Exception as e:
        status = f"error: {e}"
        with print_lock:
            print(f"Port {port} → {service_name} error: {e}")

    finally:
        sock.close()
        
    with results_lock: #store the infos into the dictionnary for the output file
        results.append({"port": port,"status": status})
            
    time.sleep(0.05) # To wait 0.05 seconds between port probes to slow down the scan.

# Handle the mapping name service
def service_name_mapping(port):
    try :
        return socket.getservbyport(port)
    except :
        return "Service name NOT FOUND"
    
# Wait if we have reached the maximum number of probes per second (the button we press before each probe).
def limited_scan(port, target_host, semaphore, rate_limiter):  
    rate_limiter.wait()  
    with semaphore:  # "Grab a scanning slot" - blocks if 100 ports already being probed.
        port_scan(target_host, port)  # Probe this single port on the target host.

# writes scan result to a json file / user may provide a filename, if not generate one auto    
def save_json(target_host, results, filename=None): 
    if filename is None: 
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S") # creates timestamp (current date then formatted to str)
        filename = f"scan_results_{timestamp}.json" # uses timestamp to name the file, so no overwrite
    
    data = { "target": target_host,"scan_results": results}

    with open(filename, "w") as f: # creates the json file
        json.dump(data, f, indent=4)  # converts the dict into json
    print(f"Results saved to {filename}")


# Saves results as a plain text file
def save_txt(target_host, results, filename):
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")  # gets current date+time as a string
    with open(filename, "w") as f:  # creates the .txt file
        f.write(f"PORT SCAN RESULTS\n")
        f.write(f"=================\n")
        f.write(f"Target : {target_host}\n")  # writes the scanned host
        f.write(f"Date   : {timestamp}\n")    # writes the date and time of the scan
        f.write(f"=================\n\n")
        for entry in results:              # loops through every scanned port result
            port = entry["port"]           # extracts the port number from the dictionary
            status = entry["status"]       # extracts the status (open/closed/filtered/error)
            service = service_name_mapping(port)  # looks up the service name for this port
            f.write(f"Port {port:<6} | {service:<20} | {status}\n")  # <6 and <20 = left-align with padding so columns line up neatly
    print(f"Results saved to {filename}")


# Saves results as a CSV file
def save_csv(target_host, results, filename):
    with open(filename, "w", newline="") as f:  # creates the .csv file
        writer = csv.writer(f)
        writer.writerow(["target", "port", "service", "status"])  # writes the header row
        for entry in results:              # loops through every scanned port result
            port = entry["port"]           # extracts the port number
            status = entry["status"]       # extracts the status
            service = service_name_mapping(port)  # looks up the service name
            writer.writerow([target_host, port, service, status])  # writes one row per port
    print(f"Results saved to {filename}")


# Detects the file extension and calls the right save function
def save_results(target_host, results, filename):
    _, ext = os.path.splitext(filename)     # extracts the extension e.g. ".txt"
    ext = ext.lower()                       # makes it lowercase to handle .TXT, .JSON etc.

    if ext == ".json" or ext == "":         # default to json if no extension given
        if ext == "":
            filename = filename + ".json"   # auto-add .json if user forgot the extension
            print("No extension provided — defaulting to .json")
        save_json(target_host, results, filename)
    elif ext == ".txt":
        save_txt(target_host, results, filename)
    elif ext == ".csv":
        save_csv(target_host, results, filename)
    else:
        print(f"Unknown extension '{ext}' — defaulting to .json")
        filename = filename + ".json"
        save_json(target_host, results, filename)

# configures command-line options + returns them
def parse_arguments():  
    parser = argparse.ArgumentParser(description="Simple Multithreaded Port Scanner") # Explains to user what the program does

    parser.add_argument("target",help="Target IP address or hostname")
    parser.add_argument("-s", "--start-port", type=int,default=1, help="Start port (default: 1)")
    parser.add_argument("-e", "--end-port", type=int, default=1024, help="End port (default: 1024)")
    parser.add_argument("-t", "--threads", type=int, default=100, help="Maximum number of concurrent threads")
    parser.add_argument("-r", "--rate-limit", type=int,default=10, help="Maximum number of port probes per second (default: 10)")
    parser.add_argument("-o", "--output", default=None, help="Output filename with extension: .json, .txt or .csv (e.g. results.txt)")
    
    return parser.parse_args() # Reads the command-line arguments/Convert them to obj/Returns obj to program


def main():
    args = parse_arguments() # Calls the argparse function/contains all CLI param

    target_host = args.target   # Stores the target IP from the CLI
    port_start = args.start_port # Stores the starting port number
    port_end = args.end_port    # Stores the ending port number
    thread_limit = args.threads # Stores the max of simultaneous threads
    output_file = args.output   # Stores output filename if user provides it

    # If no output filename provided, generate one with .json extension
    if output_file is None:
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        output_file = f"scan_results_{timestamp}.json"

    semaphore = threading.Semaphore(thread_limit)  # Limit to 100 simultaneous port probes to avoid overwhelming the target
    rate_limiter = RateLimiter(args.rate_limit)  # User controlled rate limit via -r flag
    threads = []  # Empty list to track all active port scanning threads

    for port in range(port_start, port_end + 1):  # Loop through every port in the scan range
        t = threading.Thread(
            target=limited_scan, 
            args=(port, target_host, semaphore, rate_limiter))  # Assign one thread per port probe, passing all needed variables including rate limiter
        threads.append(t)  # Register thread in our tracking list
        t.start()          # Launch the port probe immediately

    for t in threads:
        t.join()  # Wait for all port probes to finish before reporting scan complete

    results.sort(key=lambda x: x["port"]) # Ensures ports appear in order in the file
    save_results(target_host, results, output_file) 

    print("\nPort Scanning is Complete.")  # Confirm scan has finished


if __name__ == "__main__":
    main()
