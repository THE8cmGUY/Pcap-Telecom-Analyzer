# parser/pcap_parser.py

from scapy.all import rdpcap, IP, TCP, UDP
from typing import List, Dict


class PcapParser:
    def __init__(self, pcap_file: str):
        self.pcap_file = pcap_file

    def parse_packets(self) -> List[Dict]:
        """
        Parses PCAP file and extracts telecom-relevant packet fields.
        Returns a list of packet dictionaries.
        """
        packets = rdpcap(self.pcap_file)
        parsed_packets = []

        for pkt in packets:
            if IP not in pkt:
                continue  # Skip non-IP traffic

            packet_info = {
                "timestamp": float(pkt.time),
                "src_ip": pkt[IP].src,
                "dst_ip": pkt[IP].dst,
                "protocol": pkt[IP].proto,
                "packet_size": len(pkt),
                "src_port": None,
                "dst_port": None,
                "transport": None
            }

            if TCP in pkt:
                packet_info["transport"] = "TCP"
                packet_info["src_port"] = pkt[TCP].sport
                packet_info["dst_port"] = pkt[TCP].dport

            elif UDP in pkt:
                packet_info["transport"] = "UDP"
                packet_info["src_port"] = pkt[UDP].sport
                packet_info["dst_port"] = pkt[UDP].dport

            else:
                packet_info["transport"] = "OTHER"

            parsed_packets.append(packet_info)

        return parsed_packets
