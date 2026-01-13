# main.py

from parser.pcap_parser import PcapParser
from flows.flow_builder import FlowBuilder
from metrics.traffic_qos import TrafficQoSMetrics
from metrics.protocol_metrics import ProtocolMetrics
from exporters.json_exporter import JSONExporter
from exporters.csv_exporter import CSVExporter
import argparse


def main():
    parser = argparse.ArgumentParser(description="PCAP Telecom Analyzer")
    parser.add_argument("--pcap", required=True, help="Input PCAP file")
    parser.add_argument("--output", required=True, help="Output file")
    parser.add_argument(
        "--format",
        choices=["json", "csv"],
        default="json",
        help="Output format"
    )
    args = parser.parse_args()

    packets = PcapParser(args.pcap).parse_packets()
    flows = FlowBuilder().process_packets(packets)

    protocol_metrics = ProtocolMetrics.compute(packets)

    flow_metrics_list = []
    for flow_key, flow_data in flows.items():
        metrics = TrafficQoSMetrics.compute(flow_data)
        flow_metrics_list.append({
            "src_ip": flow_key[0],
            "dst_ip": flow_key[1],
            "src_port": flow_key[2],
            "dst_port": flow_key[3],
            "transport": flow_key[4],
            **metrics
        })

    if args.format == "json":
        output_data = {
            "summary": {
                "total_packets": len(packets),
                "total_flows": len(flows)
            },
            "protocol_metrics": protocol_metrics,
            "flow_metrics": flow_metrics_list
        }
        JSONExporter.export(output_data, args.output)

    else:
        CSVExporter.export(flow_metrics_list, args.output)

    print(f"Metrics exported to {args.output}")


if __name__ == "__main__":
    main()
