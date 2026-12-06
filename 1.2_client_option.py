import socket
# let import threading for the side by side iinput and recv
from threading import Thread

HOST = '127.0.0.1'
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST,PORT))   #call server
print('Client connected')

# simple 1st message --> send name
# client_name = input('Enter your name: ')
# client.sendall(client_name.encode())
# ======================================================================
while True:
    choice = input('1 = login or 2 = create account: ')
    if choice == '1': print('\n===Login===\n')
    elif choice == '2': print('\n===Sign Up===\n')
    username = input('Username: ')
    password = input('Password: ')

    # catch empty
    if choice not in ['1','2']  or username == '' or password == '':
        print('forget something ^^^')
        continue

    client.sendall(f'{choice}|{username}|{password}'.encode())
    reply = client.recv(1024).decode()
    if reply == 'OK':
        print(f'\n===Welcome {username}===')
        break

    print(reply)

client_name = username
# ======================================================================

# new func for multi threading
def receive_message():
    while True:
        try:
            data = client.recv(1024)
        except OSError as e:
            break
        # server close detect
        if data == b'':
            print('\nServer closed!!')
            break

        print(f'\n{data.decode()}\n{client_name}: ', end='')

receive_thread = Thread(target= receive_message, daemon= True)
receive_thread.start()


while True:
    msg = input(f'{client_name}: ')
    if msg == 'exit':
        client.send(msg.encode())
        break

    client.send(msg.encode())

print('start disconnecting')
client.close()
print('disconnected!!')