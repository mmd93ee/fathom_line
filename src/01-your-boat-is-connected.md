title: Your boat is connected. Is it protected?
slug: your-boat-is-connected
order: 1
standfirst: An introduction to the quieter cyber risks on board; AIS that trusts what it hears, GPS that is easy to jam, and networks that were never designed with an adversary in mind.
---
A modern vessel, whether a forty foot cruiser or a superyacht on charter, now carries more electronics than most small offices did fifteen years ago. AIS transponders, chartplotters, satellite comms, onboard WiFi for guests and crew, and engine monitoring systems that phone home to the manufacturer. All of it sits on a network, and most of that network was never designed with an adversary in mind.

The likely risks are quieter than an attacker cutting the engines mid Atlantic, and arguably more useful to understand because of it.

## AIS was built for safety

Automatic Identification System transponders broadcast a vessel's position, course, speed, and identity to anyone listening within VHF range. AIS was designed in the 1990s to prevent collisions, and it does that job well. It was never designed to verify that the data being broadcast is genuine.

There is no encryption on an AIS signal and no signing. Any receiver can read it, and a moderately capable transmitter can put a message on the air that looks exactly like a legitimate vessel report. A ghost ship can appear on the chart of every vessel nearby; a real vessel's position can be reported somewhere it is not; a port's vessel traffic system can be fed a picture of the harbour that does not match reality.

None of this requires exotic equipment. A software defined radio costing under a hundred pounds and some freely available software is enough to receive AIS traffic and study how it behaves. Understanding that the protocol trusts everything it hears is the first step in knowing where the exposure sits, whether for a skipper, a port operator, or an insurer pricing risk on a fleet.

## GPS jamming is cheaper and more common than most assume

Every system on board that reports a position, AIS included, is usually pulling that position from GPS. Jamming a GPS receiver does not take a nation state. A cheap consumer unit can blank reception over tens of metres, and higher power equipment can reach several kilometres depending on power and terrain.

Jamming incidents cluster in known areas. Parts of the Baltic, the eastern Mediterranean, and stretches of the Persian Gulf report elevated activity, often tied to nearby geopolitical friction more than to anything aimed at commercial or leisure traffic. A vessel caught in the middle does not need to be the target to lose its position fix, and losing that fix quietly degrades everything downstream of it, from AIS reporting to chartplotter accuracy to autopilot behaviour.

The practical answer is redundancy. Know how the systems on board behave when GPS drops out, and avoid relying on AIS or chartplotter output as the only source of position.

## Marina and port WiFi carries its own quiet risk

Guest and crew WiFi on board, and the shore side networks vessels connect to in marinas and ports, tend to get far less scrutiny than the navigation systems a few metres away. A poorly segmented onboard network can put engine monitoring, guest devices, and crew laptops on the same broadcast domain, and a laptop compromised on a marina network can become a stepping stone onto whatever it later connects to aboard.

Segmentation is the unglamorous fix, and it works. Navigation and operational technology belong on a network that guest and crew devices cannot reach, however convenient a single flat network might seem at setup.

## Why this matters beyond the individual vessel

For fleet operators, insurers, and port authorities the exposure compounds. A single spoofed AIS track can trigger a false collision alert across dozens of nearby vessels; a jammed GPS receiver on one ship in a busy shipping lane changes the risk picture for everyone around it; a compromised onboard network on a chartered vessel is a liability question as much as a technical one.

Regulation is starting to catch up, with IMO guidance and MCA requirements increasingly referencing cyber resilience alongside traditional safety of navigation, and marine insurers beginning to ask more pointed questions during underwriting. None of it moves quickly.
