#!/usr/bin/env python3
# Custom_BCube_Topo.py
# Builds a BCube(n=2, k=3) topology

# Use:
# sudo mn --custom Custom_BCube_Topo.py --topo bcube --link tc --controller=none --arp
# sudo mn --custom Custom_BCube_Topo.py --topo bcube --link tc,bw=8,delay=4ms --controller=none --arp
# sudo mn --custom Custom_BCube_Topo.py --topo bcube --link tc --controller=none --switch ovsk,failMode=secure --arp

from mininet.topo import Topo

class BCubeTopo(Topo):
    def build(self):    
        # Link parameters: bandwidth 8 Mbps, delay 4 ms
        link_config = dict(bw=8, delay='4ms')
        
        # Create all switches organized by level
        switches = {}
        switches[0] = [self.addSwitch(f's{i:02d}') for i in range(8)]  # s00-s07
        switches[1] = [self.addSwitch(f's1{i}') for i in range(8)]     # s10-s17
        switches[2] = [self.addSwitch(f's2{i}') for i in range(8)]     # s20-s27
        switches[3] = [self.addSwitch(f's3{i}') for i in range(8)]     # s30-s37
        
        # Create all hosts
        hosts = {}
        for i in range(8):  # 8 BCubes
            for j in range(2):  # 2 hosts per BCube
                h = self.addHost(f'h{i}{j}')
                hosts[f'h{i}{j}'] = h
        
        # Each host has 4 NICs connecting to one switch at each level
        # BCube_0: h00, h01
        self.addLink(hosts['h00'], switches[0][0], **link_config)  # h00 - s00
        self.addLink(hosts['h01'], switches[0][0], **link_config)  # h01 - s00
        self.addLink(hosts['h00'], switches[1][0], **link_config)  # h00 - s10
        self.addLink(hosts['h01'], switches[1][1], **link_config)  # h01 - s11
        self.addLink(hosts['h00'], switches[2][0], **link_config)  # h00 - s20
        self.addLink(hosts['h01'], switches[2][1], **link_config)  # h01 - s21
        self.addLink(hosts['h00'], switches[3][0], **link_config)  # h00 - s30
        self.addLink(hosts['h01'], switches[3][1], **link_config)  # h01 - s31
        
        # BCube_1: h10, h11
        self.addLink(hosts['h10'], switches[0][1], **link_config)  # h10 - s01
        self.addLink(hosts['h11'], switches[0][1], **link_config)  # h11 - s01
        self.addLink(hosts['h10'], switches[1][0], **link_config)  # h10 - s10
        self.addLink(hosts['h11'], switches[1][1], **link_config)  # h11 - s11
        self.addLink(hosts['h10'], switches[2][2], **link_config)  # h10 - s22
        self.addLink(hosts['h11'], switches[2][3], **link_config)  # h11 - s23
        self.addLink(hosts['h10'], switches[3][2], **link_config)  # h10 - s32
        self.addLink(hosts['h11'], switches[3][3], **link_config)  # h11 - s33
        
        # BCube_2: h20, h21
        self.addLink(hosts['h20'], switches[0][2], **link_config)  # h20 - s02
        self.addLink(hosts['h21'], switches[0][2], **link_config)  # h21 - s02
        self.addLink(hosts['h20'], switches[1][2], **link_config)  # h20 - s12
        self.addLink(hosts['h21'], switches[1][3], **link_config)  # h21 - s13
        self.addLink(hosts['h20'], switches[2][0], **link_config)  # h20 - s20
        self.addLink(hosts['h21'], switches[2][1], **link_config)  # h21 - s21
        self.addLink(hosts['h20'], switches[3][4], **link_config)  # h20 - s34
        self.addLink(hosts['h21'], switches[3][5], **link_config)  # h21 - s35
        
        # BCube_3: h30, h31
        self.addLink(hosts['h30'], switches[0][3], **link_config)  # h30 - s03
        self.addLink(hosts['h31'], switches[0][3], **link_config)  # h31 - s03
        self.addLink(hosts['h30'], switches[1][2], **link_config)  # h30 - s12
        self.addLink(hosts['h31'], switches[1][3], **link_config)  # h31 - s13
        self.addLink(hosts['h30'], switches[2][2], **link_config)  # h30 - s22
        self.addLink(hosts['h31'], switches[2][3], **link_config)  # h31 - s23
        self.addLink(hosts['h30'], switches[3][6], **link_config)  # h30 - s36
        self.addLink(hosts['h31'], switches[3][7], **link_config)  # h31 - s37
        
        # BCube_4: h40, h41
        self.addLink(hosts['h40'], switches[0][4], **link_config)  # h40 - s04
        self.addLink(hosts['h41'], switches[0][4], **link_config)  # h41 - s04
        self.addLink(hosts['h40'], switches[1][4], **link_config)  # h40 - s14
        self.addLink(hosts['h41'], switches[1][5], **link_config)  # h41 - s15
        self.addLink(hosts['h40'], switches[2][4], **link_config)  # h40 - s24
        self.addLink(hosts['h41'], switches[2][5], **link_config)  # h41 - s25
        self.addLink(hosts['h40'], switches[3][0], **link_config)  # h40 - s30
        self.addLink(hosts['h41'], switches[3][1], **link_config)  # h41 - s31
        
        # BCube_5: h50, h51
        self.addLink(hosts['h50'], switches[0][5], **link_config)  # h50 - s05
        self.addLink(hosts['h51'], switches[0][5], **link_config)  # h51 - s05
        self.addLink(hosts['h50'], switches[1][4], **link_config)  # h50 - s14
        self.addLink(hosts['h51'], switches[1][5], **link_config)  # h51 - s15
        self.addLink(hosts['h50'], switches[2][6], **link_config)  # h50 - s26
        self.addLink(hosts['h51'], switches[2][7], **link_config)  # h51 - s27
        self.addLink(hosts['h50'], switches[3][2], **link_config)  # h50 - s32
        self.addLink(hosts['h51'], switches[3][3], **link_config)  # h51 - s33
        
        # BCube_6: h60, h61
        self.addLink(hosts['h60'], switches[0][6], **link_config)  # h60 - s06
        self.addLink(hosts['h61'], switches[0][6], **link_config)  # h61 - s06
        self.addLink(hosts['h60'], switches[1][6], **link_config)  # h60 - s16
        self.addLink(hosts['h61'], switches[1][7], **link_config)  # h61 - s17
        self.addLink(hosts['h60'], switches[2][4], **link_config)  # h60 - s24
        self.addLink(hosts['h61'], switches[2][5], **link_config)  # h61 - s25
        self.addLink(hosts['h60'], switches[3][4], **link_config)  # h60 - s34
        self.addLink(hosts['h61'], switches[3][5], **link_config)  # h61 - s35
        
        # BCube_7: h70, h71
        self.addLink(hosts['h70'], switches[0][7], **link_config)  # h70 - s07
        self.addLink(hosts['h71'], switches[0][7], **link_config)  # h71 - s07
        self.addLink(hosts['h70'], switches[1][6], **link_config)  # h70 - s16
        self.addLink(hosts['h71'], switches[1][7], **link_config)  # h71 - s17
        self.addLink(hosts['h70'], switches[2][6], **link_config)  # h70 - s26
        self.addLink(hosts['h71'], switches[2][7], **link_config)  # h71 - s27
        self.addLink(hosts['h70'], switches[3][6], **link_config)  # h70 - s36
        self.addLink(hosts['h71'], switches[3][7], **link_config)  # h71 - s37

# Register the topology with Mininet
topos = {'bcube': (lambda: BCubeTopo())}