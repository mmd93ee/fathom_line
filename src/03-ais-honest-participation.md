title: AIS was designed for honest participation, and the trust in the protocol reflects that
slug: ais-honest-participation
order: 3
standfirst: The Automatic Identification System was built for a world where getting every vessel to take part was the safety problem, and the assumptions that followed now apply to decisions the designers did not have in mind.
---
What does an AIS receiver check about a message before it puts a vessel on the screen? Very little, and the reason lies in what the system was built to do. The Automatic Identification System (AIS) broadcasts a vessel's identity, position, course, and speed over VHF radio at intervals of between two and 180 seconds (Kessler, 2020), and its data now feeds insurance decisions, sanctions screening, and legal evidence as well as navigation.

## Where AIS came from

The history of AIS in the United States is commonly traced to the Exxon Valdez grounding in 1989. The Oil Pollution Act of 1990 that followed called for a dependent surveillance system for tankers serving Valdez, and the existing tools had clear limits; radar range is limited, full coverage across a traffic service area was costly, and radar cannot positively identify a vessel among other vessels or objects such as ice (U.S. Coast Guard, 2011). Several approaches were tried in parallel, including a VHF system in the Dover Strait, a UHF system at the Panama Canal, and a Swedish design resembling mobile telephone technology (U.S. Coast Guard, 2011; Global Fishing Watch, n.d.).

At the international level the IMO developed AIS to improve the safety of navigation and to assist vessel traffic services, and the 1997 World Radiocommunication Conference designated two VHF channels for its use (European Radiocommunications Committee, 1999). SOLAS was amended in December 2000 to add a carriage schedule, which a 2005 United States government submission records as having been accelerated for security reasons (NTIA, 2005), and the phased introduction ran from July 2002 to July 2008 (IMO, 2001). Carriage is now required on cargo ships over 300 gross tonnage and on all passenger vessels, and many smaller craft fit it voluntarily (arXiv, 2022).

VHF suited a system whose job is local awareness. Marine VHF radios are fitted to all large vessels and most seagoing craft, so the spectrum, the antennas, and the operating practice were already in place (arXiv, 2022). AIS uses two dedicated channels and a shared time reference, which allows many transponders to use them without a central controller (arXiv, 2022), and it can detect ships within VHF range around bends and behind islands (IMO, 2001). The broadcasts are unencrypted and sent over public airwaves (Global Fishing Watch, n.d.), so any station within range can receive them. The IMO's 2012 recommendation on protecting the data link treats the two channels as a single network, and notes that disruption by any one device could affect all devices on it (IMO, 2012).

## What the protocol was built to do, and what it checks

The design goals follow from the safety problem. The value of the network rises with every vessel that transmits, so the protocol favoured simple, cheap, interoperable, and universal over anything that would make participation harder, and open reception and an absence of key management follow from that. Manipulation by a malicious participant does not appear to have been a risk the designers needed to manage, and published work describes the protocol as designed without security in mind and without any authentication strategy (SCITEPRESS, 2023).

A receiver therefore has little to go on. Published analysis describes AIS as having no authentication, no integrity checking, no timing checks, and no validity checks on the messages it carries (Kessler, 2020), so a receiver that decodes a well formed message cannot tell whether the sender is who it claims to be, whether the content was altered on the way, or whether the message is a replay of an earlier one. That was acceptable among cooperating vessels. It raises the question of which of the original assumptions still hold now that the data is used beyond navigation.

## What has been demonstrated

In 2013 researchers at Trend Micro showed that around 700 euros of AIS equipment, connected to a computer near a port, could intercept signals from nearby craft and send out modified versions that made a vessel appear somewhere it was not (Noonsite, 2013). They built a software based AIS transmitter for the purpose (Balduzzi, Pasta and Wilhoit, 2014). The same equipment could create fake vessels and structures such as lighthouses and navigational buoys, and stage a "man in the water" alert or a collision warning, and the spoofed signals appeared on the maps of online tracking services (Noonsite, 2013). A feature that lets authorities manage transponder behaviour could also be abused to make a legitimate transmitter stop broadcasting (MIT Technology Review, 2013). No direct attacks were staged on real vessels (Noonsite, 2013).

## Three ways a vessel can appear in the wrong place

Global Navigation Satellite System (GNSS) is the generic term for any satellite constellation that provides positioning, navigation, and timing services on a global or regional basis. GPS, operated by the United States, is the most prevalent; the other main systems are Galileo (European Union), GLONASS (Russian Federation), and BeiDou (China) (GPS.gov, n.d.; EUSPA, n.d.). A receiver uses the ranging and timing signals each of them broadcasts to determine its location (EUSPA, n.d.), and AIS depends on this twice over, since transponders use GNSS derived time to synchronise their transmissions with those of other stations (arXiv, 2022) and typically take the position they broadcast from a GNSS receiver. A false position at the receiver therefore becomes a false position in the AIS message.

The first case is GNSS spoofing, where a false position is fed to a vessel's receiver and the transponder broadcasts it as though it were true. An analysis of AIS path histories identified nearly 10,000 such incidents between February 2016 and November 2018, affecting 1,311 commercial vessels (Inside GNSS, n.d., reporting C4ADS, 2019), and in the Black Sea ships were reporting their AIS positions as being at airports (Goward, n.d.). The second is AIS spoofing proper, where false data is placed into AIS messages by someone other than the vessel, as in the 2013 demonstration. The cause, the responsible party, and the appropriate response differ between these two.

The third is a vessel broadcasting false identity or location data itself in order to obscure its activity. Kpler's 2025 analysis describes this as an intentional act that can conceal where sanctioned cargo was loaded or discharged, and notes that comparing AIS positions with satellite imagery is a way to confirm it (Kpler, 2025).

## Using AIS data with that in mind

Insurers draw on voyage data when assessing claims and sanctions exposure, port and terminal operators use it for arrival planning and traffic awareness, management firms and fleet operators consume it through dashboards and alerting, and lawyers weigh it as evidence. In each case the same question applies; whether the decision would change if the data turned out to have been sent by someone other than the vessel.

The practical approach is to treat AIS as one input among several. Radar, visual observation, and independent position sources each provide a check, and implausible behaviour in a feed, such as sudden jumps, duplicate identities, or positions inconsistent with reported speed, is worth flagging. Data providers can be asked how they validate and flag suspect messages, and where a decision has financial or legal consequences, corroboration with an independent source such as satellite imagery is advisable (Kpler, 2025).

Longer term, researchers have proposed ways to add sender authentication and message integrity in a backward compatible way (Kessler, 2020), and because AIS messages have little room for digital signatures, the newer VDES standard has been suggested as a way to provide authenticated messaging (Sternula, 2024). The researchers who demonstrated the problem in 2013 noted that an improved form of AIS would mean replacing the equipment already installed (MIT Technology Review, 2013).

## Sources

arXiv (2022) 'Maritime Communications: A Survey on Enabling Technologies, Opportunities, and Challenges', arXiv:2204.12824. Available at: https://arxiv.org/pdf/2204.12824 (Accessed: 21 October 2026).

Balduzzi, M., Pasta, A. and Wilhoit, K. (2014) 'AIS Exposed. Understanding Vulnerabilities and Attacks 2.0', Black Hat Asia 2014. Available at: https://www.blackhat.com/docs/asia-14/materials/Balduzzi/Asia-14-Balduzzi-AIS-Exposed-Understanding-Vulnerabilities-And-Attacks.pdf (Accessed: 21 October 2026).

C4ADS (2019) Above Us Only Stars: Exposing GPS Spoofing in Russia and Syria. Available at: https://c4ads.org/wp-content/uploads/2022/05/AboveUsOnlyStars-Report.pdf (Accessed: 21 October 2026).

European Radiocommunications Committee (1999) ERC Decision of 1 June 1999 on the Universal Shipborne Automatic Identification System (AIS) channels in the maritime VHF band, ERC/DEC/(99)17. Available at: https://docdb.cept.org/download/2238 (Accessed: 21 October 2026).

EUSPA (n.d.) 'What is GNSS'. Available at: https://www.euspa.europa.eu/eu-space-programme/galileo/what-gnss (Accessed: 21 October 2026).

Global Fishing Watch (n.d.) 'AIS for Safety and Tracking: A Brief History'. Available at: https://globalfishingwatch.org/?p=1724 (Accessed: 21 October 2026).

Goward, D.A. (n.d.) 'Russian GPS spoofing threatens safety of navigation', The Maritime Executive. Available at: https://maritime-executive.com/editorials/report-russian-gps-spoofing-threatens-safety-of-navigation (Accessed: 21 October 2026).

GPS.gov (n.d.) 'What is a Global Navigation Satellite System?'. Available at: https://www.gps.gov/node/209 (Accessed: 21 October 2026).

Inside GNSS (n.d.) 'New Report Details GNSS Spoofing Including Denial-of-Service Attacks'. Available at: https://insidegnss.com/?p=180524 (Accessed: 21 October 2026).

International Maritime Organization (2001) Resolution A.917(22): Guidelines for the Onboard Operational Use of Shipborne Automatic Identification Systems (AIS). Available at: https://law.resource.org/pub/us/cfr/ibr/inc/imo/imo.a.0917.2001.pdf (Accessed: 21 October 2026).

International Maritime Organization (2012) Resolution MSC.347(91): Recommendation for the Protection of the AIS VHF Data Link. Available at: https://wwwcdn.imo.org/localresources/en/KnowledgeCentre/IndexofIMOResolutions/MSCResolutions/MSC.347(91).pdf (Accessed: 21 October 2026).

Kessler, G.C. (2020) 'Protected AIS: A Demonstration of Capability Scheme to Provide Authentication and Message Integrity', TransNav, the International Journal on Marine Navigation and Safety of Sea Transportation. Available at: https://www.transnav.eu/Article_Protected_AIS_A_Demonstration_Kessler,54,1002.html (Accessed: 21 October 2026).

Kpler (2025) 'AIS Spoofing: Fast Track to Sanctions', 10 November. Available at: https://www.kpler.com/blog/ais-spoofing-fast-track-to-sanctions (Accessed: 21 October 2026).

MIT Technology Review (2013) 'Ship Tracking Hack Makes Tankers Vanish from View', 18 October. Available at: https://www.technologyreview.com/2013/10/18/82918/ship-tracking-hack-makes-tankers-vanish-from-view/ (Accessed: 21 October 2026).

National Telecommunications and Information Administration (NTIA) (2005) Letter to the FCC International Bureau, WAC/058, 15 April. Available at: https://transition.fcc.gov/bureaus/ib/wrc-07/wac/wac_6/doc/wac058_ntia_letter_15apr2005.pdf (Accessed: 21 October 2026).

Noonsite (2013) 'AIS concern, serious vulnerability to hacking', 22 October. Available at: https://www.noonsite.com/?p=79057 (Accessed: 21 October 2026).

SCITEPRESS (2023) 'AIS Authentication Using Certificateless Cryptography'. Available at: https://www.scitepress.org/Papers/2023/120546/120546.pdf (Accessed: 21 October 2026).

Sternula (2024) 'Solutions to security problems in AIS and NAVTEX'. Available at: https://www.sternula.com/wp-content/uploads/2024/05/2024-05-06-ais2-mms-s-100.pdf (Accessed: 21 October 2026).

U.S. Coast Guard (2011) 'The Automatic Identification System: Then, Now, and in the Future', Proceedings, Spring. Available at: https://apps.dtic.mil/sti/pdfs/ADA551029.pdf (Accessed: 21 October 2026).
