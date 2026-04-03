import socket
import threading

host = '127.0.0.1'  # change to server IP for friends
port = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((host, port))

username = input("Choose your username: ")

def receive():
    while True:
        try:
            message = client.recv(1024).decode()

            if message == "USERNAME":
                client.send(username.encode())
            else:
                print(message)
        except:
            print("An error occurred!")
            client.close()
            break

def write():
    while True:
        msg = input("")
        message = f"{username}: {msg}"
        client.send(message.encode())

threading.Thread(target=receive).start()
threading.Thread(target=write).start()
