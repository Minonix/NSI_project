from twisted.internet import protocol, reactor, threads
from twisted.protocols import basic
import urllib.request
import threading
import os
import encoding

recievedDataFilePATH = "src/python/server/data.tmp" #TODO: peut-etre a modifier l'ors de la mise en prod

class Server():
    """
    misc infos on how the server works :

    connected clients are managed with a dictionnary : {"client_ip": client, "client2_ip": client2, ect...}
    it simplify sending data to a single/specifics clients 

    in most cases the Main Methods are the only one needed outside the class to run a working server, the utils ones can be used for specific usages 

    """

    def __init__(self, port="22222"):
        self.port = port
        self.factory = self.ClientFactory()
        self.factory.server_instance = self
        
        try :
            with open(recievedDataFilePATH, "x"):
                pass
        except:
            pass
        tmp = self.getRecievedData()

    
    # == Utils ==
    
    def getPublicIp(self):
        return urllib.request.urlopen('https://ident.me').read().decode('utf8')
    
    def getLanIp(self):
        import socket
        return socket.gethostbyname(socket.gethostname())


    def getLanConnectionCode(self):
        return encoding.encoder(self.getLanIp())
    
    def getPublicConnectionCode(self):
        return encoding.encoder(self.getPublicIp())
    
    def setPort(self, port):
        self.port = port

    def __run__(self):
        """
        run the server Listener,
        used to recive data from clients
        """
        reactor.listenTCP(self.port, self.factory)
        if not reactor.running:  # Prevent multiple reactor instances
            reactor.run(installSignalHandlers=0)
        


    # == Protocols/Factories ==

    class ClientsProtocol(basic.LineReceiver):

        # Manage Clients Connection here

        def connectionMade(self):
            client_ip = self.transport.getPeer().host  # Get client IP
            print(f"New client connected from {client_ip}!")
            self.factory.clients[client_ip] = self  # Store client with IP as key

        def connectionLost(self, reason):
            client_ip = self.transport.getPeer().host  # Get client IP
            print(f"Client {client_ip} disconnected!")
            if client_ip in self.factory.clients:
                del self.factory.clients[client_ip]  # Remove client from dictionary
        
        def dataReceived(self, line): # write data in a file so it can be used later
            global recievedDataFilePATH
            
            client_ip = self.transport.getPeer().host
            #print(client_ip + ":" + line.decode() + "\n")
            with open(recievedDataFilePATH, mode="a+") as f:
                f.writelines(client_ip + " : " + line.decode() + "\n")
        
        def lineReceived(self, line): # write data in a file so it can be used later
            global recievedDataFilePATH
            
            client_ip = self.transport.getPeer().host
            #print(client_ip + ":" + line.decode() + "\n")
            with open(recievedDataFilePATH, mode="a+") as f:
                f.writelines(client_ip + " : " + line.decode() + "\n")
                

    class ClientFactory(protocol.ServerFactory):
        """
        add the clientsProtocol and the client dict to the factory
        """
        protocol = None
        def __init__(self):
            self.clients = {}
            self.protocol = Server.ClientsProtocol

    
    # == Main Methods ==

    def start(self):
        """
        method to call in order to start the server
        """
        thread = threading.Thread(target=self.__run__, daemon=True)
        thread.start()
        print(f"Server started on port {self.port}")

    def broadcastMessage(self, message):
        """
        Sends a message to all connected clients
        """
        for client in self.factory.clients.values():
            client.sendLine(message.encode('utf-8'))
    
    def boardcastMessageToClient(self, message, ip):
        """
        Send a message to the specified client
        args :
            message : str
            ip : str

        """
        for client in self.factory.clients.keys():
            print("client ? " + client + "/ ip : " + ip)
            if client.strip() == ip.strip():
                print(f"send {message} to {ip}")
                self.factory.clients.get(client).sendLine(message.encode('utf-8'))

    def boardcastMessageToClients(self, message, ips):
        """
        Send a message to the specified clients
        args :
            message :str
            ips : list [str, str, ...]
        """
        for client in self.factory.clients.keys():
            if client in ips:
                self.factory.clients.get(client).sendLine(message.encode('utf-8'))

    def getRecievedData(self):
        '''
        renvoie sous forme de listes tout les messages recus (stockées dans recievedDataFilePATH) puis les effaces
        '''
        global recievedDataFilePATH
        with open(recievedDataFilePATH, mode="r") as f:
            lines = f.readlines()
        with open(recievedDataFilePATH, mode="w") as f:
            f.write("")
        if len(lines)>0:
            return lines
        else : return -1
    
    def hasRecievedNewData(self):
        '''
        si recievedDataFilePATH est vide renvoie false sinon renvoie true
        sert a check si il y a des nouveau msgs
        '''
        global recievedDataFilePATH
        try :
            with open(recievedDataFilePATH, mode="r") as f:
                lines = f.readlines()
            return len(lines)>0
        except :
            return False

    
    


def exemple_server():
    #create a server object and start the listener
    server = Server(22222)
    server.start()
    data = []
    print(server.getLanIp())
    
    
    import time
    while True: #server logic here
        time.sleep(3)
        server.broadcastMessage("Hello Clients!")
        server.broadcastMessage("Hello Clients!")
        if server.hasRecievedNewData():
            #data = server.getRecievedData()
            print(data)

# exemple_server()


