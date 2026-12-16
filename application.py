#!/usr/bin/python3
from mininet.topo import Topo
from mininet.net import Mininet
from mininet.node import Node
from mininet.log import setLogLevel, info
from mininet.cli import CLI
from mininet.node import Intf

class LinuxRouter(Node):
    def config(self, mpls=False, skip_intfs=(), **params):
        super(LinuxRouter, self).config(**params)
        self.cmd('sysctl -w net.ipv4.ip_forward=1')
        if mpls:
            self.cmd('sysctl -w net.mpls.platform_labels=100000')
            self.cmd('sysctl -w net.mpls.conf.lo.input=1')
            for intf in self.intfNames():
                if intf not in skip_intfs:
                    self.cmd(f'sysctl -w net.mpls.conf.{intf}.input=1')

    def terminate(self):
        super(LinuxRouter, self).terminate()


class NetworkTopo(Topo):
    def build(self, **_opts):
        # Adding routers
        ce_r1 = self.addHost('ce_r1', cls=LinuxRouter, ip = None)
        ce_r2 = self.addHost('ce_r2', cls=LinuxRouter, ip = None)
        pe1 = self.addHost('pe1', cls=LinuxRouter, ip = None, mpls=True, skip_intfs=('pe1-eth1'))
        p1 = self.addHost('p1', cls=LinuxRouter, ip = None, mpls=True)
        p2 = self.addHost('p2', cls=LinuxRouter, ip = None , mpls=True)
        p3 = self.addHost('p3', cls=LinuxRouter, ip = None, mpls=True)
        p4 = self.addHost('p4', cls=LinuxRouter, ip = None, mpls=True)
        p5 = self.addHost('p5', cls=LinuxRouter, ip = None, mpls=True)
        p6 = self.addHost('p6', cls=LinuxRouter, ip = None, mpls=True)
        pe2 = self.addHost('pe2', cls=LinuxRouter, ip = None, mpls=True, skip_intfs=('pe2-eth3'))

        #Adding hosts (Laptops)
        lap_ce_r1 = self.addHost(name='lap_ce_r1',
                          ip='192.168.0.2/24',
                          defaultRoute='via 192.168.0.1')
        lap_ce_r2 = self.addHost(name='lap_ce_r2',
                          ip='192.168.1.2/24',
                          defaultRoute='via 192.168.1.1')
  
        # Router - Router (Customer Edge to Provider Edge) links
        self.addLink(ce_r1,
                     pe1,
                     intfName1='ce-r1-eth0',
                     intfName2='pe1-eth1',
                     params1={'ip': '10.0.1.2/30'},
                     params2={'ip': '10.0.1.1/30'})
        self.addLink(ce_r2,
                     pe2,
                     intfName1='ce-r2-eth0',
                     intfName2='pe2-eth3',
                     params1={'ip': '10.0.2.2/30'},
                     params2={'ip': '10.0.2.1/30'})


        # Router - Router (Provider Edge to Provider) links
        self.addLink(pe1,
                     p1,
                     intfName1='pe1-eth0',
                     intfName2='p1-eth0',
                     params1={'ip': '10.0.0.1/30'},
                     params2={'ip': '10.0.0.2/30'})
        self.addLink(pe1,
                     p2,
                     intfName1='pe1-eth2',
                     intfName2='p2-eth0',
                     params1={'ip': '10.0.4.1/30'},
                     params2={'ip': '10.0.4.2/30'})
        self.addLink(pe1,
                     p3,
                     intfName1='pe1-eth3',
                     intfName2='p3-eth0',
                     params1={'ip': '10.0.3.1/30'},
                     params2={'ip': '10.0.3.2/30'})
        self.addLink(pe2,
                     p4,
                     intfName1='pe2-eth0',
                     intfName2='p4-eth3',
                     params1={'ip': '10.0.15.1/30'},
                     params2={'ip': '10.0.15.2/30'})
        self.addLink(pe2,
                     p5,
                     intfName1='pe2-eth1',
                     intfName2='p5-eth3',
                     params1={'ip': '10.0.16.1/30'},
                     params2={'ip': '10.0.16.2/30'})
        self.addLink(pe2,
                     p6,
                     intfName1='pe2-eth2',
                     intfName2='p6-eth3',
                     params1={'ip': '10.0.18.1/30'},
                     params2={'ip': '10.0.18.2/30'})


        # Router - Router (Provider to Provider) links
        # R1 Links
        self.addLink(p1,
                     p4,
                     intfName1='p1-eth3',
                     intfName2='p4-eth0',
                     params1={'ip': '10.0.7.1/30'},
                     params2={'ip': '10.0.7.2/30'})
        self.addLink(p1,
                     p5,
                     intfName1='p1-eth2',
                     intfName2='p5-eth1',
                     params1={'ip': '10.0.6.1/30'},
                     params2={'ip': '10.0.6.2/30'})
        self.addLink(p1,
                     p2,
                     intfName1='p1-eth1',
                     intfName2='p2-eth5',
                     params1={'ip': '10.0.5.1/30'},
                     params2={'ip': '10.0.5.2/30'})

        # R2 Links
        self.addLink(p2,
                     p4,
                     intfName1='p2-eth1',
                     intfName2='p4-eth1',
                     params1={'ip': '10.0.11.1/30'},
                     params2={'ip': '10.0.11.2/30'})
        self.addLink(p2,
                     p5,
                     intfName1='p2-eth2',
                     intfName2='p5-eth0',
                     params1={'ip': '10.0.8.1/30'},
                     params2={'ip': '10.0.8.2/30'})
        self.addLink(p2,
                     p6,
                     intfName1='p2-eth3',
                     intfName2='p6-eth1',
                     params1={'ip': '10.0.9.1/30'},
                     params2={'ip': '10.0.9.2/30'})
        self.addLink(p2,
                     p3,
                    intfName1='p2-eth4',
                    intfName2='p3-eth1',
                    params1={'ip': '10.0.10.1/30'},
                    params2={'ip': '10.0.10.2/30'})

        # R3 Links
        self.addLink(p3,
                     p5,
                     intfName1='p3-eth2',
                     intfName2='p5-eth5',
                     params1={'ip': '10.0.12.1/30'},
                     params2={'ip': '10.0.12.2/30'})
        self.addLink(p3,
                     p6,
                     intfName1='p3-eth3',
                     intfName2='p6-eth0',
                     params1={'ip': '10.0.13.1/30'},
                     params2={'ip': '10.0.13.2/30'})
        

        #R4 and R5 Links
        
        self.addLink(p4,
                     p5,
                     intfName1='p4-eth2',
                     intfName2='p5-eth2',
                     params1={'ip': '10.0.14.1/30'},
                     params2={'ip': '10.0.14.2/30'})
        self.addLink(p5,
                     p6,
                     intfName1='p5-eth4',
                     intfName2='p6-eth2',
                     params1={'ip': '10.0.17.1/30'},
                     params2={'ip': '10.0.17.2/30'})
                    


# Direct router-to-host links
        self.addLink(ce_r1, 
                     lap_ce_r1,
                    intfName1='ce-r1-eth1',
                    params1={'ip': '192.168.0.1/24'})
        self.addLink(ce_r2, 
                     lap_ce_r2,
                    intfName1='ce-r2-eth1',
                    params1={'ip': '192.168.1.1/24'})


        
def run():
    topo = NetworkTopo()

    net = Mininet(topo=topo, controller=None)

    for r in ['pe1','pe2','p1','p2','p3','p4','p5','p6']:
        n = net[r]
        n.cmd('sysctl -w net.ipv4.conf.all.rp_filter=0')
        n.cmd('sysctl -w net.ipv4.conf.default.rp_filter=0')

    pe1 = net.get('pe1')
    pe2 = net.get('pe2')
    Intf('eth1', node=pe1)
    Intf('eth2', node=pe2)

    info(net['ce_r1'].cmd("/usr/lib/frr/frrinit.sh start 'ce_r1'"))
    info(net['ce_r2'].cmd("/usr/lib/frr/frrinit.sh start 'ce_r2'"))
    info(net['pe1'].cmd("/usr/lib/frr/frrinit.sh start 'pe1'"))
    info(net['pe2'].cmd("/usr/lib/frr/frrinit.sh start 'pe2'"))
    info(net['p1'].cmd("/usr/lib/frr/frrinit.sh start 'p1'"))
    info(net['p2'].cmd("/usr/lib/frr/frrinit.sh start 'p2'"))
    info(net['p3'].cmd("/usr/lib/frr/frrinit.sh start 'p3'"))
    info(net['p4'].cmd("/usr/lib/frr/frrinit.sh start 'p4'"))
    info(net['p5'].cmd("/usr/lib/frr/frrinit.sh start 'p5'"))
    info(net['p6'].cmd("/usr/lib/frr/frrinit.sh start 'p6'"))

    net.start()

    pe1.cmd('ip addr add 192.168.56.201/24 dev eth1')
    pe1.cmd('ip link set eth1 up')
    pe2.cmd('ip addr add 192.168.56.202/24 dev eth2')
    pe2.cmd('ip link set eth2 up')
    CLI(net)



    info(net['ce_r1'].cmd("/usr/lib/frr/frrinit.sh stop 'ce_r1'"))
    info(net['ce_r2'].cmd("/usr/lib/frr/frrinit.sh stop 'ce_r2'"))
    info(net['pe1'].cmd("/usr/lib/frr/frrinit.sh stop 'pe1'"))
    info(net['pe2'].cmd("/usr/lib/frr/frrinit.sh stop 'pe2'"))
    info(net['p1'].cmd("/usr/lib/frr/frrinit.sh stop 'p1'"))
    info(net['p2'].cmd("/usr/lib/frr/frrinit.sh stop 'p2'"))
    info(net['p3'].cmd("/usr/lib/frr/frrinit.sh stop 'p3'"))
    info(net['p4'].cmd("/usr/lib/frr/frrinit.sh stop 'p4'"))
    info(net['p5'].cmd("/usr/lib/frr/frrinit.sh stop 'p5'"))
    info(net['p6'].cmd("/usr/lib/frr/frrinit.sh stop 'p6'"))

    net.stop()

if __name__ == '__main__':
    setLogLevel('info')
    run()

