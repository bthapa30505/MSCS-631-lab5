#!/usr/bin/env python3
"""
Demo script to test the proxy server caching functionality
"""

import socket
import time
import sys

def send_request(proxy_host='localhost', proxy_port=8888, target_url='www.example.com'):
    """Send a single request through the proxy and measure response time"""
    
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        start_time = time.time()
        
        # Connect to proxy
        client_socket.connect((proxy_host, proxy_port))
        
        # Send request
        request = f"GET /{target_url} HTTP/1.0\r\nHost: {target_url}\r\n\r\n"
        client_socket.send(request.encode('utf-8'))
        
        # Receive response
        response = b""
        while True:
            data = client_socket.recv(4096)
            if not data:
                break
            response += data
        
        end_time = time.time()
        response_time = end_time - start_time
        
        # Check if response was successful (any valid HTTP response)
        response_str = response.decode('utf-8', errors='ignore')
        if ("HTTP/" in response_str and 
            any(code in response_str for code in ["200 OK", "301", "302", "304", "404", "403", "500"])):
            status = "SUCCESS"
        else:
            status = "ERROR"
        
        return status, response_time, len(response)
        
    except Exception as e:
        return f"ERROR: {e}", 0, 0
    finally:
        client_socket.close()

def demo_caching(proxy_port=8888, target_url='www.example.com'):
    """Demonstrate caching by making multiple requests"""
    
    print(f"=== Proxy Server Caching Demo ===")
    print(f"Proxy Port: {proxy_port}")
    print(f"Target URL: {target_url}")
    print(f"Make sure your proxy server is running on port {proxy_port}!")
    print()
    
    # First request (should be cache miss)
    print("1. First request (cache miss - fetching from web server):")
    status1, time1, size1 = send_request(proxy_port=proxy_port, target_url=target_url)
    print(f"   Status: {status1}")
    print(f"   Response Time: {time1:.3f} seconds")
    print(f"   Response Size: {size1} bytes")
    print()
    
    # Small delay
    time.sleep(1)
    
    # Second request (should be cache hit)
    print("2. Second request (cache hit - serving from cache):")
    status2, time2, size2 = send_request(proxy_port=proxy_port, target_url=target_url)
    print(f"   Status: {status2}")
    print(f"   Response Time: {time2:.3f} seconds")
    print(f"   Response Size: {size2} bytes")
    print()
    
    # Third request (should also be cache hit)
    print("3. Third request (cache hit - serving from cache):")
    status3, time3, size3 = send_request(proxy_port=proxy_port, target_url=target_url)
    print(f"   Status: {status3}")
    print(f"   Response Time: {time3:.3f} seconds")
    print(f"   Response Size: {size3} bytes")
    print()
    
    # Analysis
    print("=== Analysis ===")
    if "SUCCESS" in status1 and "SUCCESS" in status2 and "SUCCESS" in status3:
        print(f"✓ All requests successful!")
        print(f"✓ First request (cache miss): {time1:.3f}s")
        print(f"✓ Second request (cache hit): {time2:.3f}s")
        print(f"✓ Third request (cache hit): {time3:.3f}s")
        
        if time2 < time1 and time3 < time1:
            speedup2 = time1 / time2 if time2 > 0 else float('inf')
            speedup3 = time1 / time3 if time3 > 0 else float('inf')
            print(f"Speedup: {speedup2:.1f}x (2nd request), {speedup3:.1f}x (3rd request)")
        else:
            print("Cache might not be working as expected (timing).")
            
        if size2 == size3:
            print("Cached response sizes are consistent.")
            if size1 != size2:
                print("ℹ First response size differs (normal for some servers).")
        else:
            print("Response sizes differ - check implementation.")
    else:
        print("Some requests failed. Check proxy server and network connection.")
        print(f"   Statuses: {status1}, {status2}, {status3}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        port = int(sys.argv[1])
    else:
        port = 8888
    
    target = input("Enter target URL to test caching (default: www.example.com): ").strip()
    if not target:
        target = "www.example.com"
    
    demo_caching(port, target) 