import socket 

serverSocket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

serverSocket.bind(("localhost", 12000))

print("server is on")

message, address = serverSocket.recvfrom(1024)

print("got message:", message.decode())

reply = "Go Trojans!"

serverSocket.sendto(reply.encode(), address)
