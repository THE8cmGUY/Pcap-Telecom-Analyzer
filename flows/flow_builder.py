# flows/flow_builder.py

from collections import defaultdict
from typing import Dict, List, Tuple


class FlowBuilder:
    def __init__(self):
        self.flows = defaultdict(self._new_flow)

    def _new_flow(self) -> Dict:
        return {
            "packet_count": 0,
            "total_bytes": 0,
            "start_time": None,
            "end_time": None,
            "timestamps": [],
            "packet_sizes": []
        }

    def process_packets(self, packets: List[Dict]) -> Dict[Tuple, Dict]:
        """
        Groups packets into 5-tuple flows.
        """
        for pkt in packets:
            if pkt["src_port"] is None or pkt["dst_port"] is None:
                continue  # Skip non-TCP/UDP flows

            flow_key = (
                pkt["src_ip"],
                pkt["dst_ip"],
                pkt["src_port"],
                pkt["dst_port"],
                pkt["transport"]
            )

            flow = self.flows[flow_key]

            ts = pkt["timestamp"]
            size = pkt["packet_size"]

            flow["packet_count"] += 1
            flow["total_bytes"] += size
            flow["timestamps"].append(ts)
            flow["packet_sizes"].append(size)

            if flow["start_time"] is None or ts < flow["start_time"]:
                flow["start_time"] = ts

            if flow["end_time"] is None or ts > flow["end_time"]:
                flow["end_time"] = ts

        return self.flows
