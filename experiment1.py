C:\Users\keerthisri>ipconfig

Windows IP Configuration


Wireless LAN adapter Local Area Connection* 1:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :

Wireless LAN adapter Local Area Connection* 2:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :

Wireless LAN adapter Wi-Fi:

   Connection-specific DNS Suffix  . : bbrouter
   IPv6 Address. . . . . . . . . . . : 2401:9640:7000:d0cc:26d7:7bff:aab0:9374
   Temporary IPv6 Address. . . . . . : 2401:9640:7000:d0cc:98b8:f5ca:13fb:fc54
   Link-local IPv6 Address . . . . . : fe80::7e04:97b5:1f55:e7bb%14
   IPv4 Address. . . . . . . . . . . : 192.168.1.11
   Subnet Mask . . . . . . . . . . . : 255.255.255.0
   Default Gateway . . . . . . . . . : fe80::1%14
                                       192.168.1.1

C:\Users\keerthisri>ipconfig /all

Windows IP Configuration

   Host Name . . . . . . . . . . . . : LAPTOP-I9I8L2OG
   Primary Dns Suffix  . . . . . . . :
   Node Type . . . . . . . . . . . . : Mixed
   IP Routing Enabled. . . . . . . . : No
   WINS Proxy Enabled. . . . . . . . : No

Wireless LAN adapter Local Area Connection* 1:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :
   Description . . . . . . . . . . . : Microsoft Wi-Fi Direct Virtual Adapter
   Physical Address. . . . . . . . . : 26-B2-B9-6A-BD-95
   DHCP Enabled. . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . : Yes

Wireless LAN adapter Local Area Connection* 2:

   Media State . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . :
   Description . . . . . . . . . . . : Microsoft Wi-Fi Direct Virtual Adapter #2
   Physical Address. . . . . . . . . : 2A-B2-B9-6A-BD-95
   DHCP Enabled. . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . : Yes

Wireless LAN adapter Wi-Fi:

   Connection-specific DNS Suffix  . : bbrouter
   Description . . . . . . . . . . . : Realtek 8852CE WiFi 6E PCI-E NIC
   Physical Address. . . . . . . . . : 24-B2-B9-6A-BD-95
   DHCP Enabled. . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . : Yes
   IPv6 Address. . . . . . . . . . . : 2401:9640:7000:d0cc:26d7:7bff:aab0:9374(Preferred)
   Temporary IPv6 Address. . . . . . : 2401:9640:7000:d0cc:98b8:f5ca:13fb:fc54(Preferred)
   Link-local IPv6 Address . . . . . : fe80::7e04:97b5:1f55:e7bb%14(Preferred)
   IPv4 Address. . . . . . . . . . . : 192.168.1.11(Preferred)
   Subnet Mask . . . . . . . . . . . : 255.255.255.0
   Lease Obtained. . . . . . . . . . : 19 December 2026 21:05:58
   Lease Expires . . . . . . . . . . : 20 December 2026 09:05:58
   Default Gateway . . . . . . . . . : fe80::1%14
                                       192.168.1.1
   DHCP Server . . . . . . . . . . . : 192.168.1.1
   DHCPv6 IAID . . . . . . . . . . . : 119845561
   DHCPv6 Client DUID. . . . . . . . : 00-01-00-01-30-AE-24-DA-24-B2-B9-6A-BD-95
   DNS Servers . . . . . . . . . . . : 2401:9640:7731::6
                                       2401:9640:7731::7
                                       110.235.231.81
                                       144.48.72.72
                                       2401:9640:7731::6
                                       2401:9640:7731::7
   NetBIOS over Tcpip. . . . . . . . : Enabled

C:\Users\keerthisri>ping 127.0.0.1

Pinging 127.0.0.1 with 32 bytes of data:
Reply from 127.0.0.1: bytes=32 time<1ms TTL=128
Reply from 127.0.0.1: bytes=32 time<1ms TTL=128
Reply from 127.0.0.1: bytes=32 time<1ms TTL=128
Reply from 127.0.0.1: bytes=32 time<1ms TTL=128

Ping statistics for 127.0.0.1:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 0ms, Maximum = 0ms, Average = 0ms

C:\Users\keerthisri>ping 192.168.1.1

Pinging 192.168.1.1 with 32 bytes of data:
Reply from 192.168.1.1: bytes=32 time=8ms TTL=64
Reply from 192.168.1.1: bytes=32 time=2ms TTL=64
Reply from 192.168.1.1: bytes=32 time=98ms TTL=64
Reply from 192.168.1.1: bytes=32 time=23ms TTL=64

Ping statistics for 192.168.1.1:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 2ms, Maximum = 98ms, Average = 32ms

C:\Users\keerthisri>ping 8.8.8.8

Pinging 8.8.8.8 with 32 bytes of data:
Reply from 8.8.8.8: bytes=32 time=29ms TTL=117
Reply from 8.8.8.8: bytes=32 time=24ms TTL=117
Reply from 8.8.8.8: bytes=32 time=24ms TTL=117
Reply from 8.8.8.8: bytes=32 time=24ms TTL=117

Ping statistics for 8.8.8.8:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 24ms, Maximum = 29ms, Average = 25ms

C:\Users\keerthisri>nslookup google.com
DNS request timed out.
    timeout was 2 seconds.
Server:  UnKnown
Address:  2401:9640:7731::6

DNS request timed out.
    timeout was 2 seconds.
DNS request timed out.
    timeout was 2 seconds.
DNS request timed out.
    timeout was 2 seconds.
DNS request timed out.
    timeout was 2 seconds.
*** Request to UnKnown timed-out

C:\Users\keerthisri>tracert google.com

Tracing route to google.com [2404:6800:4000:1025::8a]
over a maximum of 30 hops:

  1     3 ms     2 ms     2 ms  2401:9640:7000:d0cc:66fb:92ff:fe71:809
  2    11 ms     6 ms     6 ms  hyd-tdc-bngs-26 [2401:9640:7730::2]
  3    10 ms     6 ms     4 ms  2401:9640:7730::1
  4     9 ms     5 ms     5 ms  2401:9640:7720::a
  5   161 ms   203 ms   100 ms  2401:9640:7720::2
  6    68 ms    45 ms    54 ms  lcbomp-in-f138.1e100.net [2404:6800:4000:1025::8a]

Trace complete.

C:\Users\keerthisri>getmac

Physical Address    Transport Name
=================== ==========================================================
24-B2-B9-6A-BD-95   \Device\Tcpip_{60EFA00D-B5A4-4307-87C0-F7D3B6D28E49}








