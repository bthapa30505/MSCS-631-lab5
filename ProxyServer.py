from socket import *
import sys
import os

if len(sys.argv) <= 1:
    print('Usage : "python ProxyServer.py server_port"\n[server_port : Port number for proxy server]')
    sys.exit(2)

# Create a server socket, bind it to a port and start listening
tcpSerSock = socket(AF_INET, SOCK_STREAM)
# Fill in start.
port = int(sys.argv[1])
tcpSerSock.bind(('', port))
tcpSerSock.listen(1)
# Fill in end.

print(f'Proxy server started on port {port}')

while 1:
    # Start receiving data from the client
    print('Ready to serve...')
    tcpCliSock, addr = tcpSerSock.accept()
    print('Received a connection from:', addr)
    
    try:
        message = tcpCliSock.recv(1024).decode('utf-8')  # Fill in start. # Fill in end.
        print(message)
        
        # Check if message is empty or invalid
        if not message or len(message.split()) < 2:
            tcpCliSock.close()
            continue
            
        # Extract the filename from the given message
        print(message.split()[1])
        filename = message.split()[1].partition("/")[2]
        print(filename)
        fileExist = "false"
        filetouse = "/" + filename
        print(filetouse)
        
        try:
            # Check whether the file exist in the cache
            f = open(filetouse[1:], "rb")
            outputdata = f.read()
            f.close()
            fileExist = "true"
            
            # ProxyServer finds a cache hit and generates a response message
            tcpCliSock.send("HTTP/1.0 200 OK\r\n".encode('utf-8'))
            tcpCliSock.send("Content-Type:text/html\r\n".encode('utf-8'))
            # Fill in start.
            tcpCliSock.send("\r\n".encode('utf-8'))
            tcpCliSock.send(outputdata)
            # Fill in end.
            print('Read from cache')
            
        # Error handling for file not found in cache
        except IOError:
            if fileExist == "false":
                # Create a socket on the proxyserver
                c = socket(AF_INET, SOCK_STREAM)  # Fill in start. # Fill in end.
                hostn = filename.replace("www.", "", 1)
                print(hostn)
                
                try:
                    # Connect to the socket to port 80
                    # Fill in start.
                    c.connect((hostn, 80))
                    # Fill in end.
                    
                    # Send HTTP GET request to the web server
                    http_request = f"GET / HTTP/1.0\r\nHost: {filename}\r\n\r\n"
                    c.send(http_request.encode('utf-8'))
                    
                    # Read the response into buffer
                    # Fill in start.
                    response = b""
                    while True:
                        data = c.recv(4096)
                        if not data:
                            break
                        response += data
                    # Fill in end.
                    
                    # Create a new file in the cache for the requested file.
                    # Also send the response in the buffer to client socket and the corresponding file in the cache
                    tmpFile = open("./" + filename, "wb")
                    # Fill in start.
                    # Split headers and body
                    if b"\r\n\r\n" in response:
                        headers, body = response.split(b"\r\n\r\n", 1)
                        tmpFile.write(body)  # Cache only the body
                        tcpCliSock.send(response)  # Send full response with headers
                    else:
                        tmpFile.write(response)
                        tcpCliSock.send(response)
                    tmpFile.close()
                    c.close()
                    # Fill in end.
                    
                except Exception as e:
                    print(f"Error connecting to server: {e}")
                    # Fill in start.
                    tcpCliSock.send("HTTP/1.0 500 Internal Server Error\r\n".encode('utf-8'))
                    tcpCliSock.send("Content-Type:text/html\r\n".encode('utf-8'))
                    tcpCliSock.send("\r\n".encode('utf-8'))
                    tcpCliSock.send("<html><body><h1>500 Internal Server Error</h1></body></html>".encode('utf-8'))
                    # Fill in end.
            else:
                # HTTP response message for file not found
                # Fill in start.
                tcpCliSock.send("HTTP/1.0 404 Not Found\r\n".encode('utf-8'))
                tcpCliSock.send("Content-Type:text/html\r\n".encode('utf-8'))
                tcpCliSock.send("\r\n".encode('utf-8'))
                tcpCliSock.send("<html><body><h1>404 Not Found</h1></body></html>".encode('utf-8'))
                # Fill in end.
                
    except Exception as e:
        print(f"Error handling client request: {e}")
    
    # Close the client socket
    tcpCliSock.close()

# This line is unreachable due to infinite loop, but included for completeness
# Fill in start.
# tcpSerSock.close()  # This would be reached if we break out of the while loop
# Fill in end. 