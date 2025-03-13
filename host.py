from ia import *
import sqlite3

my_connexion = sqlite3.connect("log.db")
my_cursor = my_connexion.cursor()


def Host():
    server = Server(22222)
    server.start()
    print(server.getLanConnectionCode())
    data = []
    while True:
        if server.hasRecievedNewData():
            data = server.getRecievedData()
        for message in data:
            ip, msg = message.split(":")
            if ip not in players: