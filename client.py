
import socket
import ssl

'''
def receive_messages():
    while True:
        data = client_socket.recv(1024).decode()
        if not data:
            break
        print(data) 

def send_messages():
    while True:
        #get user input
        user_input = input()
        #encode and send input to server
        client_socket.send(user_input.encode())
'''

#create a socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#wrap socket with ssl 

#connect to server-
'''
note- starting with hardcoding the ip and port number for testing purposes.
Could add another functionality to make it more realistic: DNS/Hostname resolution or
Local network discovery.
'''
server_address = ('127.0.0.1', 12345)
client_socket.connect(server_address)


while True:
    # Receive message from server
    data = client_socket.recv(1024).decode()
    if not data:
        break
    print(data)

    # Get user input and send it back
    user_input = input()
    if user_input.lower() == 'exit':
        break
    client_socket.send(user_input.encode())

#close socket
client_socket.close()
