from twisted_client import Client
import threading
from flask import Flask, request, jsonify
import encoding
import host as hst
import os
import webbrowser
import twisted_server #replace this with the file with bastos server logic
index = os.path.abspath("../index.html")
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

app = Flask(__name__)

@app.route('/host')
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
    num = request.args.get("number", "USER")
    dif = request.args.get("difficulty", "1")
    thm = request.args.get("theme", "General")

    username = request.args.get("username", "USER")
    threading.Thread(target=hst.host_launch(num, dif, thm, PORT), daemon=True).start()
    threading.Thread(target=host, args=(username), daemon=True).start()

    return jsonify({"code":getLanConnectionCode()})


@app.route('/join')
def api_join():
    '''
    [Join a Game]
    start a client
    [args]
    code : a Join code
    '''

    username = request.args.get("username", "USER")
    code = request.args.get("code", "NONE")

    if code == "NONE" : return ()

    join(username, code)
    return jsonify({"status":"Client Started"})

@app.route('/sendmessage')
def api_sendMessage():
     
    if client_instance==None: return jsonify({"status":"No Client"})

    msg = request.args.get("msg")
    client_instance.broadcastMessage(msg)

@app.route('/skip')
def api_skip():
     
    if client_instance==None: return jsonify({"status":"No Client"})
    client_instance.broadcastMessage("None")

@app.route('/waitForMessage')
def api_getNewMessages():
    while not client_instance.hasRecievedNewData():
        pass
    data = client_instance.getRecievedData()
    return jsonify({"message":data[0]})

@app.route('/getLeaderboard')
def api_getLeaderboard():
    while not client_instance.hasRecievedNewData():
        pass
    data = client_instance.getRecievedData()
    # "1/username1:score,username2:score,ect..."
    data = data.split(",")
    dico = {}
    for i in data:
        dico.update(f"{i.split('/')[0]}", f"{i.split('/')[1].split(':')[0]} : {i.split('/')[1].split(':')[1]}")
    return jsonify(dico)

# MISC

def host(username):

    # TODO run server (the one that do api calls) code in a thread
    
    threading.Thread(target=join, args=(username, getLanConnectionCode()), daemon=True).start()

def join(username, code): #both as str
    global client_instance
    client_instance = Client(username, code)
    threading.Thread(target=client_instance.start(), daemon=True).start()
    

def sendToServer(msg):
    global client_instance
    client_instance.broadcastMessage(msg)
