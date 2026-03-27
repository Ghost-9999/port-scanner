import socket

target = input("Enter target: ")
port = int(input("Enter port: "))

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

response = client.connect_ex((target, port))
if response == 0:
    print(f"Port {port} is open")

else:
    print(f"Port {port} is closed")

client.close()
