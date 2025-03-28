from twisted_client import Client
import threading
from flask import Flask, request, jsonify
from flask_cors import CORS
import encoding
import host as hst
import os
import webbrowser
import time
import twisted_server #replace this with the file with bastos server logic

app = Flask(__name__)
CORS(app)

index = os.path.abspath("index.html") #TODO: rajouter le '../../' lors de la fabrication de la version de prod
webbrowser.open(f"file://{index}")

# GLOBALs
PORT = 22222
client_instance = None

# utils to get connection code
def getLanIp():
    import socket
    return socket.gethostbyname(socket.gethostname())
def getLanConnectionCode():
        return encoding.encoder(getLanIp())

# FLASK 

@app.route('/host', methods=['POST'])
def api_host():
    global PORT
    '''
    [Host a Game]
    start both client and server

    [args]
    username : The Username of the player
    difficulty : The difficulty
    theme : The Subject of the question
    '''

    try : 
        os.remove("log.db")
        print('os remove')
    except  : print("il n'y a pas de fichier log.db")

    data = request.json
    num = data.get("number", "1")
    dif = data.get("difficulty", "1")
    thm = data.get("theme", "General")
    username = data.get("username", "USER")

    threading.Thread(target=hst.host_launch, args=(num, dif, thm, PORT), daemon=True).start()
    threading.Thread(target=host, args=(username,), daemon=True).start()

    return jsonify({"code": getLanConnectionCode()})

@app.route('/join', methods=['POST'])
def api_join():
    '''
    [Join a Game]
    start a client
    [args]
    code : a Join code
    '''
    data = request.json
    username = data.get("username", "USER")
    code = data.get("code", "NONE")

    if code == "NONE":
        return jsonify({"status": "No code provided"})

    join(username, code)
    return jsonify({"status": "Client Started"})

@app.route('/sendmessage')
def api_sendMessage():
    if client_instance is None:
        return jsonify({"status": False})

    msg = request.args.get("msg")
    client_instance.broadcastMessage(msg)
    return jsonify({"status": True})
    

@app.route('/skip')
def api_skip():
    if client_instance is None:
        return jsonify({"status": "No Client"})
    client_instance.broadcastMessage("None")

@app.route('/waitForMessage', methods=['GET'])
def api_getNewMessages():
    """
    get server messages
    and return them to the web ui 
    """

    while not client_instance.hasRecievedNewData():
        time.sleep(0.5)
    data = client_instance.getRecievedData()
    try:
        return jsonify({"message": data[0].strip('\n'), "score" : data[1]})
    except:
        return jsonify({"message": data[0].strip('\n'), "score":None})

@app.route('/getLeaderboard')
def api_getLeaderboard():
    while not client_instance.hasRecievedNewData():
        pass
    data = client_instance.getRecievedData()
    # "1/username1:score,username2:score,ect..."
    data = data.split(",")
    dico = {}
    for i in data:
        dico.update({i.split('/')[0]: f"{i.split('/')[1].split(':')[0]} : {i.split('/')[1].split(':')[1]}"})
    return jsonify(dico)

@app.route('/quit', methods=['GET'])
def api_quit():
    global client_instance
    main_thread = threading.main_thread()
    for thread in threading.enumerate():
        if thread is not main_thread:
            print(f"try to stop thread: {thread.name}")
            # Try to stop
            if hasattr(thread, "stop"):
                thread.stop()
                
    client_instance = None
    main_thread.stop()

# MISC

def host(username):
    threading.Thread(target=join, args=(username, getLanConnectionCode()), daemon=True).start()

def join(username, code): #both as str
    global client_instance, PORT
    client_instance = Client(username, code, PORT)
    threading.Thread(target=client_instance.start, daemon=True).start()

def sendToServer(msg):
    global client_instance
    client_instance.broadcastMessage(msg)

if __name__ == '__main__':
    app.run(debug=True)
    
