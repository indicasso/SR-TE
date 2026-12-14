#!/bin/bash

for NODE in ce_r1 pe1 p1 p2 p3 p4 p5 p6 ce_r2 pe2
do
    sudo install -m 775 -o frr -g frr -d /var/log/frr/${NODE}
    sudo install -m 775 -o frr -g frrvty -d /etc/frr/${NODE}
    sudo install -m 640 -o frr -g frrvty "router_configs/${NODE}/vtysh.conf" \
            "/etc/frr/${NODE}/vtysh.conf"
    sudo install -m 640 -o frr -g frr "router_configs/${NODE}/frr.conf" \
            "/etc/frr/${NODE}/frr.conf"
    sudo install -m 640 -o frr -g frr "router_configs/${NODE}/daemons" \
            "/etc/frr/${NODE}/daemons"
done
