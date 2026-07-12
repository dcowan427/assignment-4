# Program Name: ProgramA.py
# Course: IT3883/Section XXX
# Student Name: Deandre Cowan
# Assignment Number: Assignment 4
# Due Date: XX/XX/2026
# Purpose: This program asks the user to enter a message and sends the
# message to Program B through a network socket. It then receives the
# uppercase version of the message and displays it to the user.
# Resources Used: Python socket module documentation and
# assistance understanding socket communication and debugging.

import socket


def run_program_a():
    # The server is running on the same computer as this program.
    server_address = "127.0.0.1"
    server_port = 45000

    # Create a TCP socket for communicating with Program B.
    program_a_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        # Connect Program A to Program B.
        program_a_socket.connect((server_address, server_port))
        print("Connected to Program B.")

        # Ask the user to enter a message.
        user_message = input("Enter a message to send: ")

        # Convert the message into bytes and send it to Program B.
        program_a_socket.sendall(user_message.encode("utf-8"))
        print("Message sent to Program B.")

        # Wait for the uppercase response from Program B.
        returned_data = program_a_socket.recv(1024)

        # Convert the received bytes back into a string.
        returned_message = returned_data.decode("utf-8")

        # Display the response.
        print("Response from Program B:", returned_message)

    except ConnectionRefusedError:
        print("Connection failed. Make sure Program B is running first.")

    except OSError as socket_error:
        print("A network error occurred:", socket_error)

    finally:
        # Close the socket after communication is complete.
        program_a_socket.close()
        print("Program A connection closed.")


# Start the program.
if __name__ == "__main__":
    run_program_a()