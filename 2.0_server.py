# back to socket

import socket
from threading import Lock, Thread
from database_savemsg_v2 import create_tables, create_account, login, save_messages

HOST = '127.0.0.1'
PORT = 5000
create_tables()

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST,PORT))

server.listen()
print(f'Server is listening at http://{HOST}:{PORT}')


clients =[]   # share list of every conn
lock= Lock()  # only 1 Thread can touch client at a tiem

def broadcast(msg, sender): # sender == conn
    with lock:
        for c in clients:
            if c != sender:
                try:
                    c.sendall(msg.encode())
                except OSError:  # client already gonnee
                    pass


def papers_please(conn):
    while True:
        try:
            data= conn.recv(1024)
        except ConnectionResetError as e:
            return None

        if data == b'':
            return None

        choice, username, password = data.decode().split('|')

        if choice == '1':
            if login(username, password):
                conn.sendall('OK'.encode())
                return username

            conn.sendall('wrong username or password'.encode())

        elif choice == '2':
            if create_account(username, password):
                conn.sendall('OK'.encode())
                return username

            conn.sendall('Username already taken'.encode())

        else: conn.sendall('PICK 1 OR 2 !!!'.encode())

def handle_client(conn, addr):
    # name = conn.recv(1024).decode()
    name = papers_please(conn)

    if name is None:
        conn.close()
        return

    
    # with --> set it up, let me use it , and clean it up
    #       --> (lock) --> lock at the start and unclock at the end
    # if err happend mid way, with gonna give the key back 
    with lock:
        clients.append(conn)

    print(f'{name} joined the chat from address {addr}')
    broadcast(f'{name} joined!', conn)

    while True:
        try:
            data= conn.recv(1024)
        except ConnectionResetError as e:  #@ client close hard
            break

        if data == b'':
            break


        content = data.decode()
        save_messages(name, content)

        msg = f'{name}: {content}'
        print(msg)
        
        broadcast(msg, conn)  # send to everyone

    # after break
    with lock:
        clients.remove(conn)

    print(f'{name} left')
    broadcast(f'{name} left', conn)
    conn.close()

while True:

    # sever accept and recv --> multi threading
    conn, addr = server.accept()
    assign_client_thread = Thread(target= handle_client, args= (conn, addr))
    assign_client_thread.start()



