import socket

s = socket.socket()
s.bind(('127.0.0.1', 5000))
s.listen(1)
conn, addr = s.accept()
print('connected:', addr)
print(conn.recv(1024).decode())
conn.send(b'hello from server')
conn.close()
