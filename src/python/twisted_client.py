from twisted.internet import protocol, reactor
import encoding
import threading
import os


tmp = None #used to send the username on first connection
recievedDataFilePATHClient = "client/data.tmp"

class Client() :
    
    def __init__(self, name, host, port) :
        self.name = name
        self.hostcode = host
        self.port = port
        self.factory = self.Factory(name)

        # clear + make dir if not found
        try :
            with open(recievedDataFilePATHClient, "x"):
                pass
        except:
            pass
        tmp = self.getRecievedData()

    
    def connect(self) :
        reactor.connectTCP(host=encoding.decoder(self.hostcode), port=self.port, factory=self.factory)
        if not reactor.running:  # Prevent multiple reactor instances
            reactor.run(installSignalHandlers=0)
        
    def start(self):
        """
        start listener
        """
        thread = threading.Thread(target=self.connect, daemon=True)
        thread.start()
    
    class ServerProtocol(protocol.Protocol):  #manage interaction with server
        
        def __init__(self):
            super().__init__()
        
        def connectionMade(self):
            """
            send the username to the server to get registered
            """
            global tmp
            
            self.factory.host = self
            self.factory.host.transport.write(tmp.encode('utf-8'))
            tmp = None

        def dataReceived(self, data):
            global recievedDataFilePATHClient
            
            print("recieved :" + data.decode() + "\n")
            with open(recievedDataFilePATHClient, mode="a+") as f:
                f.writelines(data.decode() + "\n")
        
        def lineReceived(self, line): # write data in a file so it can be used later
            global recievedDataFilePATHClient

            print("recieved :" + line.decode() + "\n")
            with open(recievedDataFilePATHClient, mode="a+") as f:
                f.writelines(line.decode() + "\n")

        def connectionLost(self, reason):
            print("connection lost")
            
    class Factory(protocol.ClientFactory):
        protocol = None
        
        def __init__(self, username):
            global tmp
            tmp = username
            self.username = username
            self.host = None
            self.protocol = Client.ServerProtocol
            #self.protocol.setUsername(username)

        def clientConnectionLost(self, connector, reason):
            print("Connection lost - goodbye!")
            reactor.stop()
    
    def broadcastMessage(self, message):
        """
        Sends a message to all connected clients
        """
        if (self.factory.host != None):
            self.factory.host.transport.write(message.encode('utf-8'))
    def getRecievedData(self):
        '''
        renvoie sous forme de listes tout les messages recus (stockées dans recievedDataFilePATH) puis les effaces
        '''
        global recievedDataFilePATHClient
        #os.makedirs(os.path.dirname(recievedDataFilePATHClient), exist_ok=True)
        with open(recievedDataFilePATHClient, mode="r") as f:
            lines = f.readlines()
        with open(recievedDataFilePATHClient, mode="w") as f:
            f.write("")
        if len(lines)>0:
            return lines
        else : return -1
    
    def hasRecievedNewData(self):
        '''
        si recievedDataFilePATH est vide renvoie false sinon renvoie true
        sert a check si il y a des nouveau msgs
        '''
        global recievedDataFilePATHClient
        try :
            with open(recievedDataFilePATHClient, mode="r") as f:
                lines = f.readlines()
            return len(lines)>0
        except :
            return False
        
        
def exemple_client():
    #create a server object and start the listener
    client = Client("pasdinspi", encoding.encoder("172.22.41.0"), 22222)
    client.start()


    import time
    while True: #server logic here
        time.sleep(1)
        message = "Hello Server!"
#         self.host.sendLine(message.encode('utf-8'))
        client.broadcastMessage(message)


# exemple_client()
