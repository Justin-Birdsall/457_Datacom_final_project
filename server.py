import socketserver
"""
This code comes majoritly from https://docs.python.org/3/library/socketserver.html 
The example given for TCP connections requires just a little modification 
goal is to add ability to get terminal input from both client and server.
Remove the upper functinality. 

Been a minute for python and needed to look at https://docs.python.org/3/tutorial/inputoutput.html 
"""
class MyTCPHandler(socketserver.BaseRequestHandler):
    """
    https://docs.python.org/3/library/socketserver.html 
    The request handler class for our server.
    It is instantiated once per connection to the server, and must
    override the handle() method to implement communication to the
    client.
    """

    def handle(self):
        # self.request is the TCP socket connected to the client
        pieces = [b'']
        total = 0
        #Again straight from the documentation they also list a different way reading from line instead of raw data.
        while b'\n' not in pieces[-1] and total < 10_000:
            pieces.append(self.request.recv(2000))
            total += len(pieces[-1])
        self.data = b''.join(pieces)
        print(f"Received from {self.client_address[0]}:")
        print(self.data.decode("utf-8"))
        #and we did just that ask, grab and send
        print ("Please type a message that you want to send to client")
        serverMsg = input()
        #ran into server error about bytes like object required, sending trying same method used in client sample.
        self.request.sendall(bytes(serverMsg, "utf-8"))
        # after we return, the socket will be closed.

if __name__ == "__main__":
    HOST, PORT = "localhost", 4444
    # Create the server, binding to localhost on port 4444
    with socketserver.TCPServer((HOST, PORT), MyTCPHandler) as server:
        # Activate the server; this will keep running until you
        # interrupt the program with Ctrl-C
        server.serve_forever()
