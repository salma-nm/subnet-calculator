#!/usr/bin/env python3
import ipaddress
import sys

def subnet_info(cidr):
    try:
        network = ipaddress.IPv4Network(cidr, strict=False)
        hosts = list(network.hosts())

        print("\n" + "="*45)
        print(f"  CIDR           : {cidr}")
        print(f"  Network Address: {network.network_address}")
        print(f"  Broadcast      : {network.broadcast_address}")
        print(f"  Subnet Mask    : {network.netmask}")
        print(f"  Wildcard Mask  : {network.hostmask}")
        print(f"  First Host     : {hosts[0] if hosts else 'N/A'}")
        print(f"  Last Host      : {hosts[-1] if hosts else 'N/A'}")
        print(f"  Total Hosts    : {network.num_addresses}")
        print(f"  Usable Hosts   : {len(hosts)}")
        print("="*45 + "\n")

    except ValueError as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 subnet_calc.py <IP/PREFIX>")
        print("Example: python3 subnet_calc.py 192.168.1.0/24")
    else:
        subnet_info(sys.argv[1])
