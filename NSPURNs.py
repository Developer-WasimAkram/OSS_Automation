



NSP_URN_LIST=[
"/restconf/data/nsp-equipment:network/network-element",
"/restconf/data/nsp-equipment:network/network-element/hardware-component/shelf",
"/restconf/data/nsp-equipment:network/network-element/hardware-component/card",
"/restconf/data/nsp-equipment:network/network-element/hardware-component/fan",
"/restconf/data/nsp-equipment:network/network-element/hardware-component/power-supply",
"/restconf/data/nsp-equipment:network/network-element/hardware-component/port",
"/restconf/data/nsp-equipment:/network/network-element/lag",
"/NetworkSupervision/rest/api/v1/physicalLinks",
"/sdn/api/v4/nsp/net/l3/networks",
"/restconf/data/ietf-te:te/tunnels/tunnel",
"/sdn/api/v4/mpls/lsp-paths",
"/sdn/api/v4/mpls/lsp-paths",
"/restconf/data/ietf-l2vpn-ntw:l2vpn-ntw/vpn-services/vpn-service",
"/restconf/data/ietf-l3vpn-ntw:l3vpn-ntw/vpn-services/vpn-service",
"/restconf/operations/nsp-inventory:find",
"/restconf/data/ietf-network:networks/network=TopologyId-0:4445:0-isis",
"/restconf/data/ietf-network:networks/network=TE-TopologyId-0:4445:0-isis"
]


NSP_URN_MAPPER={
0:"NODE.csv",  #"/restconf/data/nsp-equipment:network/network-element?depth=2",
1:"SHELF.csv", #"/restconf/data/nsp-equipment:network/network-element/hardware-component/shelf",
2: "CARD.csv", #"/restconf/data/nsp-equipment:network/network-element/hardware-component/card",
3:"FAN.csv",  #"/restconf/data/nsp-equipment:network/network-element/hardware-component/fan",
4:"POWER-SUPLY.csv",#"/restconf/data/nsp-equipment:network/network-element/hardware-component/power-supply",
5:"Physical_PORT.csv",#"/restconf/data/nsp-equipment:network/network-element/hardware-component/port",
6:"R_AGG_PORT.csv",#/restconf/data/nsp-equipment:/network/network-element/lag",
7:"R_LOGICAL_PORT.csv",#/restconf/operations/nsp-inventory:find",
8:"PHYSICAL_LINK.csv",#"/NetworkSupervision/rest/api/v1/physicalLinks",
9:"TUNNEL.csv",#/restconf/data/ietf-te:te/tunnels/tunnel",
10:"RSVP_PATH.csv",#"/sdn/api/v4/mpls/lsp-paths?pathType=RSVP",
11:"SRTE_PATH.csv",#"/sdn/api/v4/mpls/lsp-paths?pathType=SRTE",
12:"L2VPN.csv",#/restconf/data/ietf-l2vpn-ntw:l2vpn-ntw/vpn-services/vpn-service",
13: "L3VPN.csv",#"/restconf/data/ietf-l3vpn-ntw:l3vpn-ntw/vpn-services/vpn-service",
14:"/sdn/api/v4/nsp/net/l3/networks",
15: "ISIS_TOPOLOGY.csv",#/restconf/data/ietf-network:networks/network=TopologyId-0:4445:0-isis",
16:"ISIS_TE_TOPOLOGY.csv",#/restconf/data/ietf-network:networks/network=TE-TopologyId-0:4445:0-isis"
}