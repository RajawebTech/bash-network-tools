#!/bin/bash
# Script: check_ip.sh
# Purpose: Display the system's IP address

echo "Checking your system IP address..."

# Method 1: Using hostname command
ip_address=$(hostname -I | awk '{print $1}')

# If hostname fails, try using ip command
if [ -z "$ip_address" ]; then
    ip_address=$(ip addr show | grep 'inet ' | grep -v '127.0.0.1' | awk '{print $2}' | cut -d/ -f1 | head -n 1)
fi

# Display the result
if [ -n "$ip_address" ]; then
    echo "Your system IP address is: $ip_address"
else
    echo "Could not determine IP address ❌"
fi
