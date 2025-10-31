import socket
import ssl

# Create a TCP socket (IPv4, stream socket)
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind the socket to an IP and port
server_socket.bind(('0.0.0.0', 12345))

#listen for connections- no more than 10
server_socket.listen(10)
print('server up')

#wrap the connection with SSL- encrypt it

#Accept a single connection for now
client_socket, client_address = server_socket.accept()
print("Connection from", client_address)

#Get a username
client_socket.send("Please enter your username: ".encode())
user_name = client_socket.recv(1024).decode().strip()

#Get a message from the client
client_socket.send("Send your message: ".encode())
message = client_socket.recv(1024).decode().strip()

#broadcast functionality- for now just returning the message
client_socket.send(f"Your message was: {message}".encode())
client_socket.send("thats its for now, you can exit the client".encode())


#close sockets when done
client_socket.close()
server_socket.close()