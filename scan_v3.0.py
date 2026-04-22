import socket
import datetime as d
from concurrent.futures import ThreadPoolExecutor as thpool

print("A faster version that uses threadpool to automatically assign threads and this one uses 500 threads instead of 10 and can can scan 1000 ports in under 5 seconds")

mode = input("Enter mode: ")

# Single port mode
if mode == "s":
    target1 = input("Enter target: ")
    port = int(input("Enter port: "))
    begin1 = d.datetime.now()
    print("-" * 40)
    print(f"Scanning {target1}.....")
    print(f"Started at {begin1}")
    print("-" * 40)

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.settimeout(1.2)
    result = client.connect_ex((target1, port))
    client.close()

    if result == 0:
        print(f"Port {port} is open")
    else:
        print(f"Port {port} is closed")

    end1 = d.datetime.now()
    print("-" * 40)
    print(f"Finished at {end1}")
    print(f"Total time taken: {end1 - begin1}")
    print("-" * 40)

# Multi port mode
elif mode == "m":
    target2 = input("Enter target: ")
    portr1 = int(input("Enter lowest port: "))
    portr2 = int(input("Enter highest port: "))

    if portr1 > portr2:
        print("Error: lowest port cannot be higher than highest port")
    else:
        begin2 = d.datetime.now()
        print("-" * 40)
        print(f"Scanning {target2}.....")
        print(f"Started at {begin2}")
        print("-" * 40)

        # Each port gets its own job
        def scan_port(port):
            client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            client.settimeout(1.2)
            result = client.connect_ex((target2, port))
            client.close()
            if result == 0:
                print(f"Port {port} is open")

        with thpool(max_workers=500) as executor:
            executor.map(scan_port, range(portr1, portr2 + 1))

        end2 = d.datetime.now()
        print("-" * 40)
        print(f"Finished at {end2}")
        print(f"Total time taken: {end2 - begin2}")
        print("-" * 40)

else:
    print("Invalid mode. Enter 's' or 'm'.")
