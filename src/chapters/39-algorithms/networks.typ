#import "/src/style/page.typ": page-header, page-footer, sheet, fig-card, wide-card
#page-header("COMPUTING & ENGINEERING METHODS", "From Signal to Network", "39D", "Layers · drivers · Ethernet · addresses · TCP · protocols")
#sheet(
  wide-card("39D-01", "From physics to application",
    [$ "physical value" -> "voltage" -> "number" -> "meaning" $],
    [A computer only sees numbers. The driver is the translator for one device: it knows the registers and timing, and offers simple functions to the rest. The operating system shares processor and memory.],
    [Example: thermistor (10 kΩ at 25 °C) with a 10 kΩ divider, 3.3 V and a 12-bit converter.]),
  wide-card("39D-02", "The communication stack",
    [$ "sender: down the layers", quad "receiver: up the layers" $],
    [Each layer solves one problem and leaves the rest to its neighbors, like a letter in an envelope in a mail bag in a truck. Therefore the same web page works over cable, fiber and radio. The OSI model counts seven layers; the internet uses five.],
    [Search for faults from the bottom: cable, link light, address, port, program.]),
  fig-card("39D-03", "Ethernet frame",
    [$ eta = n/(max(n + 40, 46) + 38) $],
    [$n$ useful bytes; 40 bytes for the IP and TCP headers, 38 for Ethernet with start and gap. Many tiny messages waste the line. Cars use the same frames on one twisted pair (100BASE-T1, 1000BASE-T1).],
    [Frame with sizes in bytes and its efficiency.]),
  fig-card("39D-04", "Addresses",
    [$ N_"devices" = 2^(32 - p) - 2 $],
    [$p$ prefix length, here 24: 254 devices. Equal network part: deliver directly. Otherwise send it to the router (gateway). 10.x, 172.16–31.x and 192.168.x are private. IPv6 has 128 instead of 32 bits.],
    [Four kinds of address with everyday comparisons.]),
  fig-card("39D-05", "TCP or UDP?",
    [$ "rate" <= "window"/"round-trip time" $],
    [TCP delivers everything complete and in order: files, web, control commands. UDP sends without asking: video, speech, fast measured values, where an old value is worthless. QUIC (HTTP/3) combines both ideas.],
    [Time runs downward.]),
  fig-card("39D-06", "Common protocols",
    [$ "protocol" = "words" + "order" + "timing" $],
    [A protocol is an agreed conversation. The port number tells the computer which program gets the data. Close every port that is not needed, and use the encrypted versions: HTTPS instead of HTTP, SSH instead of Telnet.],
    [Usual port numbers; most can be changed.]),
)
#page-footer([Bus systems in vehicles and boards: see 46B. Channel capacity and error correction: see 40B. Converters: see 41B. Encryption: see 39G.])
