title: Guest WiFi and engine monitoring should never share a network
slug: guest-wifi-and-engine-monitoring
order: 2
standfirst: Flat onboard networks, manufacturer telematics that bypass the vessel's own perimeter, and why segmentation has become a class requirement.
---
Ask most crew where the onboard network ends and the operational systems begin, and on a lot of vessels the honest answer is that there is no line at all. Guest WiFi, crew laptops, the engine monitoring system that phones home to the manufacturer, the chartplotter, and the entertainment system often sit on the same flat network, reachable from the same access points, because that is how the boat was wired when convenience was the main design goal.

The arrangement is usually settled at fit out and then left alone. Most owners, skippers, and IT managers have little reason to revisit it until something forces the question.

## What a flat network means

A flat network is one where every device can, in principle, talk to every other device. There is no internal boundary between the segment a guest's phone joins to stream video and the segment carrying data to and from the engine or steering systems. On a home network this is mostly harmless. On a vessel carrying navigation, propulsion, and safety systems alongside a changing set of guests, clients, and their devices, the consequences are different.

## How an engine connects

"Engine monitoring that phones home" understates how varied this connection can be. Every major engine manufacturer now runs some form of remote monitoring, and the architecture differs considerably with vessel size and engine class.

At the simplest end, a plug in module reads the engine's proprietary data bus and pairs with an owner's phone over Bluetooth. Mercury's SmartCraft Connect Mobile is a widely used example, streaming live RPM, temperature, fuel, and fault data to the Mercury Marine app, which syncs to a cloud account and can share diagnostics with a dealer (Mercury Marine, n.d.). On many mid sized vessels a dedicated gateway instead bridges the engine's own protocol, whether J1939, SmartCraft, or a manufacturer specific standard such as Volvo Penta's EDC, onto the vessel's NMEA 2000 backbone, putting engine data on the same bus that feeds chartplotters and other navigation displays. Larger commercial engines typically run through purpose built OEM telematics hardware. Cummins' Acumen device, for instance, is designed to act as its own cellular gateway, reporting engine health directly to Cummins' cloud platform independently of anything else on the vessel (Cummins Inc., n.d.). Caterpillar, MTU, and other manufacturers run broadly equivalent systems under different names.

The specifics vary, and the pattern holds across all three. The manufacturer's monitoring path is a route onto or off the vessel that the vessel's own network design rarely accounts for, since it was built by a different company for a different purpose.

That creates two problems running in opposite directions. The first is the one already described; a flat network lets a compromised guest or crew device reach engine or navigation systems that were never meant to be exposed to untrusted traffic. The second runs the other way. A manufacturer's gateway, whether a Bluetooth module, an NMEA bridge, or a cellular telematics box, is itself a connection point outside the vessel's perimeter, since it exists to talk to the manufacturer. Where that gateway is also bridged onto the general network, to display engine data on a chartplotter or to feed a fleet management platform, it becomes an entry point the network design never accounted for, and one that whoever looks after the vessel's IT may not know exists.

Pen Test Partners describes this pattern in its review of vessel systems. Cloud connected energy and engine monitoring systems are common, and because they gather data on fuel flow, engine performance, and power management, they end up connected to several operational systems while keeping their own separate path to the internet. The firm notes that these connections are often poorly documented, frequently retrofitted without proper change control, and rarely considered in the original network design (Tierney, 2024).

## How a compromise spreads

A compromised device does not need to be aimed at the vessel to cause a problem. A laptop that picks up malware on a marina network and then joins the onboard network can become a stepping stone onto whatever else that network reaches, and a phone with a poorly secured app can do the same. Once inside a flat network, an attacker or a piece of malware has no need to find the operational technology deliberately. It only needs to look around.

At the 2017 Superyacht Investor conference in London, security researcher Campbell Murray demonstrated this, gaining control of a yacht's satellite communications, telephone system, WiFi, and navigation within thirty minutes after finding that the vessel's high power WiFi router had no separation from the rest of its systems (The Maritime Executive, 2017).

Penetration testers report the same issue years later. Pen Test Partners names zoning and segmentation failures as one of the leading root causes of the vulnerabilities it finds in maritime testing, across both new build and in service vessels (Tierney, 2024).

## Segmentation is the unglamorous fix

The fix is well established in IT and industrial security. Network segmentation splits a vessel's systems into zones that cannot reach each other without deliberate, controlled access; guest devices on one segment, crew devices on another, and navigation and operational technology on a segment neither can touch. A firewall or managed switch enforcing that separation is modest equipment compared with most of what is installed on board, and it closes the most common path from a compromised guest device to the systems that matter.

Where segmentation is missing, the usual reason is inertia. A single flat network is simpler to set up and simpler to troubleshoot, and its absence goes unnoticed until an incident. Retrofitting zones onto an existing vessel takes more planning than building them in at fit out, since cabling and access point placement were not chosen with zones in mind.

The requirement has also moved beyond guidance. IACS Unified Requirements E26 and E27, mandatory for new ships contracted from 1 July 2024, require computer based systems to be grouped into discrete security zones, with navigation and communication systems barred from sharing a zone with anything else (IACS, 2024). Read alongside the penetration testing findings, the requirement appears to respond to a pattern already observed in practice.

A useful question to ask of any vessel's network is whether a guest's device and the engine systems can reach one another. Where they can, segmentation is a modest and well understood change.

## Sources

Cummins Inc. (n.d.) 'Acumen'. Available at: https://www.cummins.com/en-na/parts-and-service/digital-products-and-services/acumen (Accessed: 5 September 2026).

International Association of Classification Societies (2024) 'IACS UR E26 and E27 Press Release'. Available at: https://iacs.org.uk/news/iacs-ur-e26-and-e27-press-release (Accessed: 5 September 2026).

Mercury Marine (n.d.) 'SmartCraft Connect Mobile'. Available at: https://www.mercurymarine.com/us/en/smartcraft/vessel-intelligence/smartcraft-connect-mobile (Accessed: 5 September 2026).

The Maritime Executive (2017) 'Hacker Demonstrates Attack on Superyacht IT Systems', May. Available at: https://maritime-executive.com/article/hacker-demonstrates-attack-on-superyacht-it-systems (Accessed: 5 September 2026).

Tierney, A. (2024) 'IACS UR E26 and E27 Guidance', Pen Test Partners. Available at: https://www.pentestpartners.com/security-blog/iacs-ur-e26-and-e27-guidance/ (Accessed: 5 September 2026).
