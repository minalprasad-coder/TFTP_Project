import socket

SERVER_PORT = 6969
BUFFER_SIZE = 516

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind(("0.0.0.0", SERVER_PORT))

print("TFTP Server Running on Port 6969...")

while True:
    data, client_addr = server.recvfrom(BUFFER_SIZE)

    opcode = int.from_bytes(data[0:2], byteorder='big')

    if opcode == 1:  # RRQ (Read Request)

        filename = data[2:].split(b'\0')[0].decode()

        print("Client requested file:", filename)

        try:
            file = open(filename, "rb")

            block_num = 1

            while True:
                file_data = file.read(512)

                packet = (
                    (3).to_bytes(2, 'big') +
                    block_num.to_bytes(2, 'big') +
                    file_data
                )

                server.sendto(packet, client_addr)

                print(f"Sent Block {block_num}")

                ack, _ = server.recvfrom(BUFFER_SIZE)

                if len(file_data) < 512:
                    break

                block_num += 1

            file.close()

            print("File transfer completed")

        except FileNotFoundError:

            error_packet = (
                (5).to_bytes(2, 'big') +
                (1).to_bytes(2, 'big') +
                b"File not found\0"
            )

            server.sendto(error_packet, client_addr)