title: Your boat is connected. Is it protected?
slug: your-boat-is-connected
order: 1
standfirst: A first look at some of the quieter cyber risks on a modern boat; AIS, GPS, and the networks that tie the electronics together.
---
A modern boat, whether a forty foot cruiser or a superyacht on charter, now carries more electronics than most small offices did fifteen years ago. There is the AIS transponder, the chartplotter, satellite comms, WiFi for guests and crew, and quite often an engine that reports back to its manufacturer. All of it ends up on a network of some kind, and very little of it was designed with anyone hostile in mind.

That sounds more dramatic than it usually is. The risks that turn up in practice are fairly quiet ones, and they are interesting partly for that reason.

## AIS was built for safety

AIS transponders broadcast a vessel's position, course, speed, and identity to anyone listening within VHF range. The system was designed in the 1990s to help ships avoid each other, and it does that well. Checking that a broadcast is genuine was simply never part of the brief.

There is no encryption on an AIS signal and no signing, so anyone can read it, and anyone with a capable transmitter can send a message that looks just like a real vessel report. In principle a ghost ship can appear on every chart nearby, a real vessel can show up somewhere it isn't, and a port's traffic picture can drift away from what is actually in the harbour.

Listening in needs very little kit. A software defined radio costing under a hundred pounds and some free software will pick up AIS traffic and show how it behaves, which is a good way to see that the protocol takes what it hears on trust.

## GPS jamming is cheaper and more common than most assume

Almost everything on board that reports a position, AIS included, takes it from GPS. Jamming a GPS receiver is well within reach of a private individual; a cheap consumer unit can blank reception over tens of metres, and higher power equipment can reach several kilometres depending on power and terrain.

Most reported jamming clusters in a few areas. Parts of the Baltic, the eastern Mediterranean, and stretches of the Persian Gulf see a lot of it, usually linked to regional tensions and rarely aimed at commercial or leisure traffic. A boat passing through can still lose its fix, and when that happens the effect runs through AIS reporting, the chartplotter, and the autopilot.

Much of the answer is familiar seamanship; a second position source, paper charts, and a rough idea of how the electronics behave when GPS drops out.

## Marina and port WiFi

Onboard WiFi, and the networks boats join in marinas and ports, tend to get less attention than the navigation kit. On a lot of boats the engine monitoring, guest devices, and crew laptops all share one network, so a laptop that picks something up on a marina connection can carry it aboard and onto everything else.

Keeping navigation and engine systems on a separate network from everyday devices is a well understood step in IT, and on a boat it is often simpler than people expect.

## Beyond the individual boat

For fleet operators, insurers, and port authorities these issues add up. A single spoofed AIS track could set off collision alerts across a busy area; a jammed receiver on one ship changes the picture for those around it; a compromised network on a chartered vessel becomes a liability question as well as a technical one.

Regulation is gradually catching up, with IMO guidance and MCA requirements referring more often to cyber resilience, and marine insurers asking more about it at underwriting. It is moving slowly, as these things tend to.
