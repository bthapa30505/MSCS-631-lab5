#!/usr/bin/env python3

import socket
import sys

def test_proxy(proxy_host='localhost', proxy_port=8888, target_url='www.google.com'):
    """Test the proxy server by sending an HTTP request"""
    
    # Create a socket
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        # Connect to the proxy server
        client_socket.connect((proxy_host, proxy_port))
        print(f"Connected to proxy server at {proxy_host}:{proxy_port}")
        
        # Create HTTP GET request through proxy
        request = f"GET /{target_url} HTTP/1.0\r\nHost: {target_url}\r\n\r\n"
        
        # Send the request
        client_socket.send(request.encode('utf-8'))
        print(f"Sent request for: {target_url}")
        
        # Receive response
        response = b""
        while True:
            data = client_socket.recv(4096)
            if not data:
                break
            response += data
        
        print("Response received:")
        print("-" * 50)
        # Print first 500 characters of response
        print(response[:500].decode('utf-8', errors='ignore'))
        if len(response) > 500:
            print(f"\n... (response continues for {len(response) - 500} more bytes)")
        print("-" * 50)
        
    except ConnectionRefusedError:
        print(f"Error: Could not connect to proxy server at {proxy_host}:{proxy_port}")
        print("Make sure the proxy server is running!")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        client_socket.close()

if __name__ == "__main__":
    if len(sys.argv) > 1:
        port = int(sys.argv[1])
    else:
        port = 8888
    
    if len(sys.argv) > 2:
        target = sys.argv[2]
    else:
        target = "www.google.com"
    
    print(f"Testing proxy server on port {port} with target {target}")
    test_proxy(proxy_port=port, target_url=target) 