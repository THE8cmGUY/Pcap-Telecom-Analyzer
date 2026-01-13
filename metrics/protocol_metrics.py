# metrics/protocol_metrics.py

from collections import Counter
from typing import List, Dict


class ProtocolMetrics:
    @staticmethod
    def compute(packets: List[Dict]) -> Dict:
        transport_counter = Counter()
        app_counter = Counter()
        tls_handshakes = {
            "client_hello": 0,
            "server_hello": 0
        }

        for pkt in packets:
            transport = pkt["transport"]
            transport_counter[transport] += 1

            src_port = pkt["src_port"]
            dst_port = pkt["dst_port"]

            # Application-layer heuristics
            if src_port == 53 or dst_port == 53:
                app_counter["DNS"] += 1

            elif src_port == 80 or dst_port == 80:
                app_counter["HTTP"] += 1

            elif src_port == 443 or dst_port == 443:
                app_counter["HTTPS"] += 1

        total_packets = sum(transport_counter.values())

        transport_distribution = {
            proto: round((count / total_packets) * 100, 2)
            for proto, count in transport_counter.items()
        }

        return {
            "transport_distribution_percent": transport_distribution,
            "application_packet_counts": dict(app_counter),
            "tls_handshake_estimates": tls_handshakes
        }
