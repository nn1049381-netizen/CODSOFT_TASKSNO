import socket
import struct

def packet_analyzer():
    host = socket.gethostbyname(socket.gethostname())

    print("NETWORK PACKET ANALYZER")
    print("-----------------------")
    print("Your IP Address:", host)
    print("Packet Analyzer Started")

    try:
        s = socket.socket(
            socket.AF_INET,
            socket.SOCK_DGRAM
        )

        s.bind(("", 12345))

        print("Waiting for packets...")
        print("Press Ctrl+C to stop")

        while True:
            data, address = s.recvfrom(65535)

            print("\nPacket Received")
            print("Source IP:", address[0])
            print("Source Port:", address[1])
            print("Packet Size:", len(data), "bytes")
            print("Packet Data:", data[:50])

    except KeyboardInterrupt:
        print("\nAnalyzer Stopped")

    except OSError as e:
        print("Error:", e)

packet_analyzer()
