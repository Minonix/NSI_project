from twisted_client import Client
import threading
from flask import Flask, request, jsonify
from flask_cors import CORS
import GameInit
import encoding
import host as hst
import os
import webbrowser
import time
import twisted_server #replace this with the file with bastos server logic  

app = Flask(__name__)
CORS(app)

index = os.path.abspath("src/index.html") #TODO: rajouter le '../../' lors de la fabrication de la version de prod
# webbrowser.open(f"file://{index}")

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

    try:
        print('log.db remove') 
        os.remove("log.db")
    except: print('probleme lors de la suppression de log.db')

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
    
    return jsonify({"message": data[0], "score" : data[1]})

@app.route('/getLeaderboard', methods=['GET'])
def api_getLeaderboard():
    # Attendre que de nouvelles données soient disponibles
    while not client_instance.hasRecievedNewData():
        pass

    # Récupérer les données
    data = client_instance.getRecievedData()
    if not data or len(data) == 0:
        return jsonify({"error": "Aucune donnée reçue"}), 400

    # Diviser les données en une liste
    try:
        data = data[0].split(",")
    except Exception as e:
        print(f"Erreur lors du traitement des données reçues : {e}")
        return jsonify({"error": "Données mal formatées"}), 500

    dico = {}

    # Parcourir chaque entrée et construire le dictionnaire
    for i in data:
        
        print("data : ",i)
        try:
            # Vérifier que la chaîne contient un `/` et un `:`
            if '/' in i:
                parts = i.split('/')
                print(parts)
                dico.update({parts[0]: parts[1]})
                    
            else:
                print(f"Entrée mal formatée ignorée : {i}")
        except Exception as e:
            print(f"Erreur lors du traitement de l'entrée '{i}': {e}")

    return jsonify(dico)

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

