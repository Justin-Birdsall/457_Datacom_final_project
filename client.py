import socket
import sys
#make sure the client and server are connecting to the same port or this won't work
HOST, PORT = "localhost", 4444
# Create a socket (SOCK_STREAM means a TCP socket)--documentation
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
    # Connect to server 
    sock.connect((HOST, PORT))
    #ask for a message from user 
    print ("Please type a message that you want to send to server")
    data = input()
    sock.sendall(bytes(data, "utf-8"))
    sock.sendall(b"\n")
    # Receive data from the server and shut down
    received = str(sock.recv(1024), "utf-8")
#very convinent from the documentation for outputing what was sent and recieved. 
print("Sent:    ", data)
print("Received:", received)
