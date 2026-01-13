# metrics/traffic_qos.py

from statistics import mean
from typing import Dict


class TrafficQoSMetrics:
    @staticmethod
    def compute(flow: Dict) -> Dict:
        timestamps = sorted(flow["timestamps"])
        packet_sizes = flow["packet_sizes"]

        duration = flow["end_time"] - flow["start_time"]
        duration = duration if duration > 0 else 1e-6  # avoid division by zero

        total_bytes = flow["total_bytes"]
        throughput_bps = (total_bytes * 8) / duration

        avg_packet_size = mean(packet_sizes)

        # Inter-arrival times
        inter_arrival = [
            timestamps[i] - timestamps[i - 1]
            for i in range(1, len(timestamps))
        ]

        avg_iat = mean(inter_arrival) if inter_arrival else 0

        # Jitter calculation
        jitter = (
            mean(
                abs(inter_arrival[i] - inter_arrival[i - 1])
                for i in range(1, len(inter_arrival))
            )
            if len(inter_arrival) > 1
            else 0
        )

        packet_rate = flow["packet_count"] / duration

        return {
            "duration_sec": round(duration, 6),
            "total_bytes": total_bytes,
            "throughput_bps": round(throughput_bps, 2),
            "avg_packet_size": round(avg_packet_size, 2),
            "packet_rate_pps": round(packet_rate, 2),
            "avg_inter_arrival_sec": round(avg_iat, 6),
            "jitter_sec": round(jitter, 6),
        }
