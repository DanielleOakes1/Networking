# danielle oakes
# CS4445

import socket

clientSocket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

msg = "Hello?"

clientSocket.sendto(msg.encode(), ("localhost", 12000))

data, server = clientSocket.recvfrom(1024)

print("server said:", data.decode())

clientSocket.close()
