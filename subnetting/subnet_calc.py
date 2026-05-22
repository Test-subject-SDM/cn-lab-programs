import ipaddress, sys

net = ipaddress.ip_network(sys.argv[1] if len(sys.argv) > 1 else '192.168.1.0/26')
print('network  :', net.network_address)
print('broadcast:', net.broadcast_address)
print('hosts    :', net.num_addresses - 2)
