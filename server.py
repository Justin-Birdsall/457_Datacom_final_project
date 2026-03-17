import socketserver
import threading
"""
Justin Birdsall

This code comes majoritly from https://docs.python.org/3/library/socketserver.html 
The example given for TCP connections requires just a little modification 
goal is to add ability to get terminal input from both client and server.
Remove the upper functinality. 

Been a minute for python and needed to look at https://docs.python.org/3/tutorial/inputoutput.html 

Most of the code for part 2 can be found in the docucumentaion for socketserver, now we need to 
import threads 
"""

class ThreadedTCPServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
    daemon_threads = True
    allow_reuse_address = True
    
class MyTCPHandler(socketserver.StreamRequestHandler):
    """
    https://docs.python.org/3/library/socketserver.html 
    The request handler class for our server.
    It is instantiated once per connection to the server, and must
    override the handle() method to implement communication to the
    client.
    """
    def reciveLoop(self):
        while True:
            data  = self.rfile.readline()
            if not data:
                break
            print("Received from client:")
            print(data.decode("utf-8"))
    def handle(self):
        #got a deprication warning about current threead and name this should avoid that now. 
        client = f'{self.client_address} on {threading.current_thread().name}'
        # self.request is the TCP socket connected to the client
        recvThread = threading.Thread(target=self.reciveLoop)
        recvThread.daemon = True
        recvThread.start()
        #Again straight from the documentation they also list a different way reading from line instead of raw data.
        while True:
            serverMsg = input()
            self.wfile.write((serverMsg+"\n").encode("utf-8")) #https://docs.python.org/3/library/socketserver.html#socketserver.DatagramRequestHandler.wfile 
    
        #print(f"Received from {self.client_address[0]}:")
        #and we did just that ask, grab and send
        #ran into server error about bytes like object required, sending trying same method used in client sample.
            #self.request.sendall(bytes(serverMsg, "utf-8"))
        # after we return, the socket will be closed.

if __name__ == "__main__":
    HOST, PORT = "localhost", 4444
    # Create the server, binding to localhost on port 4444
    with ThreadedTCPServer((HOST, PORT), MyTCPHandler) as server:
        # Activate the server; this will keep running until you
        # interrupt the program with Ctrl-C
        server.serve_forever()
