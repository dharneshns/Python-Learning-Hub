import socket

s = socket.socket()
print("Socket created")

s.bind(('localhost', 9998))

s.listen(3)
print('waiting for connection')

while True:
    c, addr = s.accept()
    print('connected with', addr)

    c.send(bytes('welcome to GTPL', 'utf-8'))

    c.close()