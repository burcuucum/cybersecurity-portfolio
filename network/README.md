# Diagnosing a failed connection on a host-only network

On 24 December 2026, a Mac received three replies from its Ubuntu 26.04.1 LTS guest after the active guest address was checked at the console. The test used UTM 5.0.9 and TShark on the Mac’s virtual bridge.

## Investigation

Two attempts using a DHCP record produced no replies and no ICMP frames. The Mac reported incomplete address resolution on the second attempt. The guest’s active IPv4 source address differed from the lease selected earlier. This explains why the first attempts could not demonstrate guest connectivity. The cause of the address difference remains unknown.

UTM had one host-only adapter and no port forwarding rules. On enp0s1, `ip r` showed only the connected IPv4 /24. The output of `ip -6 r` contained a unique local /64 and a link-local /64. Neither main table contained a default route. The Mac had forwarding enabled. These observations support isolation under the observed routing configuration. No external destination was tested and no claim is made about alternative routing policies.

## Packet evidence

The capture filter was `icmp and host <host-ip> and host <guest-ip>` on bridge100. The [frame export](frames.csv) omits endpoint identifiers and payloads.

| Echo sequence | Request frame | Reply frame | Time at bridge (ms) |
|---|---|---|---|
| 0 | 1 | 2 | 0.351 |
| 1 | 3 | 4 | 2.130 |
| 2 | 5 | 6 | 0.405 |

Each frame was 98 bytes. The ping process reported 0% loss and a mean round-trip time of 4.534 ms. The bridge measures the interval between captured frames at a different observation point. Three replies establish reachability for this sample only.

Use Wireshark display filters `icmp.type == 8` and `icmp.type == 0` to separate requests and replies. Use `icmp.seq == 1` to inspect frames 3 and 4. Run `sh extract.sh capture.pcap` with an authorised capture to reproduce the export format. The original capture is retained privately. A second extraction from the original matched the CSV byte for byte.

## Where I captured the traffic

```mermaid
flowchart LR
 M["Mac · ping"] <-->|"3 requests and 3 replies"| B["bridge100 · TShark"]
 B <-->|"UTM host-only link"| U["Ubuntu · enp0s1"]
```

The filter excluded address resolution traffic. I could verify the successful exchange but could not reconstruct the earlier ARP failure from this file.
