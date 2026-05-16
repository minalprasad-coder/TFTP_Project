import socket

SERVER_IP = "127.0.0.1"
SERVER_PORT = 6969
BUFFER_SIZE = 516

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

filename = "sample.txt"

rrq = (
    (1).to_bytes(2, 'big') +
    filename.encode() +
    b'\0octet\0'
)

client.sendto(rrq, (SERVER_IP, SERVER_PORT))

print("Request sent to server")

file = open("received_" + filename, "wb")

while True:

    data, server_addr = client.recvfrom(BUFFER_SIZE)

    opcode = int.from_bytes(data[0:2], byteorder='big')

    if opcode == 3:

        block_num = int.from_bytes(data[2:4], byteorder='big')

        file_data = data[4:]

        file.write(file_data)

        print(f"Received Block {block_num}")

        ack = (
            (4).to_bytes(2, 'big') +
            block_num.to_bytes(2, 'big')
        )

        client.sendto(ack, server_addr)

        if len(file_data) < 512:
            break

file.close()

print("File received successfully")