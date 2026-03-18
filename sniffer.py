from scapy.all import sniff, IP, TCP, UDP, Raw
from datetime import datetime

def process_packet(packet):
    # Sirf IP packets ko process karein
    if packet.haslayer(IP):
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        proto = packet[IP].proto
        
        # Protocol ka naam determine karein
        protocol_name = "Other"
        if proto == 6: protocol_name = "TCP"
        elif proto == 17: protocol_name = "UDP"
        elif proto == 1: protocol_name = "ICMP"

        print(f"\n[{timestamp}] {protocol_name} Packet: {src_ip} -> {dst_ip}")

        # TCP Details
        if packet.haslayer(TCP):
            print(f"   [!] Ports: {packet[TCP].sport} -> {packet[TCP].dport}")
            # Agar HTTP ya koi text data ho
            if packet.haslayer(Raw):
                print(f"   [+] Payload: {packet[Raw].load[:50]}...") # Pehle 50 characters

        # UDP Details
        elif packet.haslayer(UDP):
            print(f"   [!] Ports: {packet[UDP].sport} -> {packet[UDP].dport}")

# --- Execution Start ---
print("="*50)
print("     CYBERSECURITY INTERNSHIP - NETWORK SNIFFER")
print("="*50)
print(f"[*] Sniffing started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("[*] Press Ctrl+C to stop and generate report.")
print("-"*50)

try:
    # count=0 ka matlab hai chalta rahe jab tak stop na karein
    sniff(prn=process_packet, store=False)
except KeyboardInterrupt:
    print("\n\n[*] Sniffing stopped by user.")
    print("[*] Task 1 Completed Successfully.")