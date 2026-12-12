title: Guest WiFi and engine monitoring on the same network
slug: guest-wifi-and-engine-monitoring
order: 2
standfirst: How onboard networks tend to get wired, how engine telematics talks to the outside world, and where segmentation comes in.
---
Ask where the onboard network ends and the operational systems begin, and on plenty of vessels the answer is that there isn't really a line. Guest WiFi, crew laptops, the engine monitoring that reports back to the manufacturer, the chartplotter, and the entertainment system often share one flat network, because that was the simplest way to wire the boat.

It is an understandable choice at fit out, and it rarely gets revisited afterwards because nothing obviously goes wrong.

## What a flat network means

On a flat network every device can, in principle, talk to every other device. Nothing separates a guest's phone streaming video from the systems exchanging data with the engine or steering. At home that hardly matters. On a vessel with navigation, propulsion, and safety systems, and a changing cast of guests and their devices, it matters rather more.

## How an engine connects

"Engine monitoring that phones home" covers a surprisingly wide range of setups. Most major engine manufacturers now offer some form of remote monitoring, and the details vary with the size of the vessel and the engine.

At the simple end, a plug in module reads the engine's own data bus and pairs with the owner's phone over Bluetooth. Mercury's SmartCraft Connect Mobile is a common example, streaming live RPM, temperature, fuel, and fault data to the Mercury Marine app, which syncs to a cloud account and can share diagnostics with a dealer (Mercury Marine, n.d.). On many mid sized vessels a gateway instead bridges the engine's protocol, whether J1939, SmartCraft, or a manufacturer standard such as Volvo Penta's EDC, onto the NMEA 2000 backbone, so engine data travels on the same bus as the chartplotter and other navigation displays. Larger commercial engines usually have dedicated OEM telematics hardware. Cummins' Acumen device, for instance, acts as its own cellular gateway and reports engine health straight to Cummins' cloud platform, independently of anything else on board (Cummins Inc., n.d.). Caterpillar, MTU, and others have broadly similar systems under different names.

Across all three the common thread is that the manufacturer's monitoring creates a route on and off the vessel that the onboard network wasn't designed around, since a different company built it for a different purpose.

That route works in two directions. A flat network can let a compromised guest or crew device reach engine or navigation systems that were never meant to see untrusted traffic. Going the other way, a manufacturer's gateway, whether a Bluetooth module, an NMEA bridge, or a cellular box, has its own link to the outside world. If it is also bridged onto the general network, to show engine data on a chartplotter or feed a fleet platform, it becomes another way in, and possibly one that whoever looks after the boat's IT doesn't know about.

Pen Test Partners has written about exactly this. Cloud connected energy and engine monitoring systems are common, and because they collect data on fuel flow, engine performance, and power management, they end up connected to several operational systems while keeping their own path to the internet. The firm notes that these connections are often poorly documented, frequently added later without much change control, and rarely part of the original network design (Tierney, 2024).

## How a compromise spreads

A device doesn't have to be aimed at the vessel to cause trouble. A laptop that picks up malware on a marina network and later joins the onboard network brings it along, and a phone with a poorly secured app can do the same. On a flat network the operational systems are simply there to be found.

At the 2017 Superyacht Investor conference in London, security researcher Campbell Murray showed how this plays out, gaining control of a yacht's satellite communications, telephone system, WiFi, and navigation within thirty minutes after finding that its high power WiFi router had no separation from the rest of its systems (The Maritime Executive, 2017).

Penetration testers still report much the same thing years later. Pen Test Partners lists zoning and segmentation failures among the main root causes of the vulnerabilities it finds in maritime testing, on new builds and older vessels alike (Tierney, 2024).

## Where segmentation comes in

Segmentation is a long established idea in IT and industrial security. The vessel's systems are split into zones that can't reach one another without a deliberate rule allowing it; guest devices in one, crew devices in another, and navigation and operational technology in a third. The firewall or managed switch that does this is modest kit next to most of what is installed on board, and it closes off the most common route from a guest's device to anything important.

Where it is missing, it is usually because one network is easier to set up and troubleshoot, and nobody notices the difference until something happens. Adding zones to an existing boat takes more planning than building them in, since the cabling and access points were placed without them in mind.

For new ships it has become a requirement. IACS Unified Requirements E26 and E27, mandatory for new ships contracted from 1 July 2024, require computer based systems to be grouped into discrete security zones, with navigation and communication systems kept in a zone of their own (IACS, 2024). Alongside the penetration testing findings, that looks like a response to something already being seen in practice.

On most boats the quick check is whether a guest's phone can reach the engine systems. Sometimes it can, and changing that is usually a fairly small job.

## Sources

Cummins Inc. (n.d.) 'Acumen'. Available at: https://www.cummins.com/en-na/parts-and-service/digital-products-and-services/acumen (Accessed: 5 September 2026).

International Association of Classification Societies (2024) 'IACS UR E26 and E27 Press Release'. Available at: https://iacs.org.uk/news/iacs-ur-e26-and-e27-press-release (Accessed: 5 September 2026).

Mercury Marine (n.d.) 'SmartCraft Connect Mobile'. Available at: https://www.mercurymarine.com/us/en/smartcraft/vessel-intelligence/smartcraft-connect-mobile (Accessed: 5 September 2026).

The Maritime Executive (2017) 'Hacker Demonstrates Attack on Superyacht IT Systems', May. Available at: https://maritime-executive.com/article/hacker-demonstrates-attack-on-superyacht-it-systems (Accessed: 5 September 2026).

Tierney, A. (2024) 'IACS UR E26 and E27 Guidance', Pen Test Partners. Available at: https://www.pentestpartners.com/security-blog/iacs-ur-e26-and-e27-guidance/ (Accessed: 5 September 2026).
