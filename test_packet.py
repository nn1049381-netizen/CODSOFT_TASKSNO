import socket

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.sendto(b"Hello Network Analyzer", ("127.0.0.1", 12345))

print("Test Packet Sent Successfully!")

s.close()
