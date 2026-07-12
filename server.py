# Program Name: ProgramB.py
# Course: IT3883/Section XXX
# Student Name: Deandre Cowan
# Assignment Number: Assignment 4
# Due Date: 06/10/2026
# Purpose: This program listens for a connection from Program A. After
# receiving a message, it converts the message to uppercase, prints the
# uppercase message, and sends it back to Program A.
# Resources Used: Python socket module documentation
# assistance understanding socket communication and debugging.

import socket


def run_program_b():
    # Use the local computer's IP address and an available port.
    listening_address = "127.0.0.1"
    listening_port = 45000

    # Create a TCP socket for listening to Program A.
    program_b_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Allow the port to be reused shortly after the program closes.
    program_b_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    try:
        # Attach the socket to the selected IP address and port.
        program_b_socket.bind((listening_address, listening_port))

        # Listen for one incoming connection.
        program_b_socket.listen(1)

        print("Program B is waiting for Program A...")
        print("Listening on port", listening_port)

        # Accept the connection from Program A.
        connection_socket, client_address = program_b_socket.accept()
        print("Program A connected from:", client_address)

        try:
            # Receive the message sent by Program A.
            received_data = connection_socket.recv(1024)

            # Convert the received bytes into a regular string.
            received_message = received_data.decode("utf-8")

            # Convert the message to uppercase.
            uppercase_message = received_message.upper()

            # Print the uppercase message in Program B.
            print("Uppercase message:", uppercase_message)

            # Send the uppercase version back to Program A.
            connection_socket.sendall(uppercase_message.encode("utf-8"))
            print("Uppercase message sent back to Program A.")

        finally:
            # Close the individual connection to Program A.
            connection_socket.close()
            print("Connection to Program A closed.")

    except OSError as socket_error:
        print("A network error occurred:", socket_error)

    finally:
        # Close Program B's main listening socket.
        program_b_socket.close()
        print("Program B closed.")


# Start the program.
if __name__ == "__main__":
    run_program_b()