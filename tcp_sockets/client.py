import socket

s = socket.socket()
s.connect(('127.0.0.1', 5000))
s.send(b'hello from client')
print(s.recv(1024).decode())
s.close()
