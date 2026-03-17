"""
For the second part of the project we need to modify the client side quite a bit from
the first part. Looking at a few websites and the documentation for socetserver I think
we need to make a main class for client now. 

https://cs.lmu.edu/~ray/notes/pythonnetexamples/
https://pandeyshikha075.medium.com/building-a-chat-server-and-client-in-python-with-socket-programming-c76de52cc1d5
"""
import threading
import socket
import sys
def reciveLoop(sockfile):
    while True:
        data  = sockfile.readline()
        if not data:
            break
        print("Received from server:")
        print(data.decode("utf-8"))

#make sure the client and server are connecting to the same port or this won't work
HOST, PORT = "localhost", 4444
# Create a socket (SOCK_STREAM means a TCP socket)--documentation
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
    # Connect to server 
    sock.connect((HOST, PORT))
    #we want a file that we can red and write to 
    sockfile = sock.makefile("rwb") #https://docs.python.org/3/library/socket.html#socket.socket.makefile
    #ask for a message from user 
    recvThread = threading.Thread(target=reciveLoop, args=(sockfile,))
    recvThread.daemon = True
    recvThread.start()
    print ("Please type a message that you want to send to server")
    while True:
        data = input()
        sockfile.write(bytes(data, "utf-8"))
        sock.sendall(bytes(data+"\n", "utf-8"))#Cand send unless in bytes error a bytes-like object is required, not 'str'
    # Receive data from the server and shut down
    received = str(sock.recv(1024), "utf-8")
#very convinent from the documentation for outputing what was sent and recieved. 
print("Sent:    ", data)
print("Received:", received)
