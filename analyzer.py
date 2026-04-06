from scapy.all import rdpcap, IP, DNS
from collections import Counter

def analyze_pcap(file):
    packets = rdpcap(file)
    
    ips = []
    dns_queries = []

    for pkt in packets:
        if IP in pkt:
            ips.append(pkt[IP].src)
            ips.append(pkt[IP].dst)

        if pkt.haslayer(DNS) and pkt[DNS].qd is not None:
            try:
                dns_queries.append(pkt[DNS].qd.qname.decode())
            except:
                pass

    print("\n--- IP Analysis ---")
    ip_count = Counter(ips)

    for ip, count in ip_count.most_common(10):
        if ip.startswith("192.168") or ip.startswith("10.") or ip.startswith("172."):
            print(f"[LOCAL] {ip} -> {count} times")
        else:
            print(f"[EXTERNAL] {ip} -> {count} times")

    print("\n--- DNS Queries ---")
    for q in set(dns_queries):
        print(q)


if __name__ == "__main__":
    file = input("Enter pcap/pcapng file path: ")
    analyze_pcap(file)