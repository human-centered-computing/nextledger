# NextLedger — Blockchain & Record Integrity

[English](README.md) · [Deutsch](README.de.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md)

## Purpose

NextLedger ist das eigenständige gemeinsame Modul für Datenintegrität und Nachweise auf einer zugangsbeschränkten Blockchain von NextLife. Kryptografische Nachweise für autorisierte Datensatzrevisionen ermöglichen die Erkennung von Manipulationen, Kürzungen und unbefugten Ersetzungen in unabhängig verwalteten Prüfbereichen. Das Modul gibt keine Währung aus und besitzt keine Quelldaten.

## Record Lifecycle

`Record revision → cryptographic commitment → digital signature → append-only evidence → independent verification`

## Scope

- Versionierte kryptografische Verpflichtungen, signierte Nachweishüllen, nur anhängbare Belege und überprüfbare Nachweise erstellen.
- Autorisierte Korrekturen als neue verknüpfte Revision, Rücknahme oder Ablösung erfassen; frühere Nachweise nicht unbemerkt überschreiben.
- Dokumente und strukturierte Daten außerhalb der Blockchain im autorisierten Quellsystem, NextData oder NextStorage halten; verschlüsselte Speicherung und Aufbewahrung nach Richtlinie. Keine personenbezogenen Rohdaten, Zugangsdaten, Stimmzettel oder verknüpfbaren Personenkennungen auf der Blockchain. Auch Hashes und Metadaten können Daten offenlegen; randomisierte Verpflichtungen und minimale genehmigte Metadaten verwenden.
- Unabhängige Überprüfung und organisationsübergreifende Governance; ein einzelner Administrator bedeutet keine unabhängige Manipulationsresistenz. Hyperledger Fabric ist der bevorzugte Kandidat für einen synthetischen Pilotversuch; Version, Lizenz, Bedrohungen und Betrieb werden zuvor geprüft.
- Ausstehende, gültig bestätigte, ungültige und nicht überprüfbare Belege unterscheiden. Ein Nachweis bestätigt Integrität, nicht Wahrheit, Rechtmäßigkeit, menschliche Genehmigung oder Nutzen.

## Network Topology

Harran University und Human-Centered Computing (HCC) bilden die zwei vorgesehenen logischen Organisationen. Synthetischer Pilot: vier SmartBFT-Orderer (zwei je Organisation), je ein Peer und Endorsement beider Organisationen. Ein fehlerhafter Orderer ist unter den Annahmen tolerierbar, nicht der Ausfall einer ganzen Organisation. Weitere Institutionen können über geprüfte, versionierte Mitgliedschaftsregeln beitreten. Keine bestätigte institutionelle Teilnahme oder produktive Bereitstellung.

[English specification](docs/NETWORK-TOPOLOGY.md) · [Turkish](docs/NETWORK-TOPOLOGY.tr.md)

## Module Boundaries

NextLedger verantwortet kryptografische Nachweise, Belege und anhängbare Revisionsreferenzen, nicht Quelldaten, Identitäten, Autorisierung oder unabhängige Prüfentscheidungen. NextID/NextRole identifizieren und autorisieren, NextApproval dokumentiert menschliche Entscheidungen, NextAudit prüft unabhängig, NextLog liefert beschränkte Betriebsereignisse, NextMonitor überwacht und NextConfig hält private Einstellungen und Schlüsselreferenzen. NextCollect, NextContribution, NextResult und NextApproval liefern geeignete Nachweise. NextVote wahrt das Wahlgeheimnis; nur genehmigte aggregierte oder nicht zuordenbare Nachweise.

## References

- [Architecture & evidence contract (English)](docs/ARCHITECTURE.md)
- [Synthetic pilot acceptance plan (English)](docs/SYNTHETIC-PILOT.md)
- [NextLedger](https://github.com/human-centered-computing/nextledger)
- [Framework-Spezifikation](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextLedger/README.de.md)
- [NextRoadmap-Analyse](https://github.com/human-centered-computing/nextroadmap/tree/main/NextLedger)
- [Security & Governance](https://github.com/human-centered-computing/nextlife/tree/main/Security-and-Governance)
- [Hyperledger Fabric documentation](https://hyperledger-fabric.readthedocs.io/en/latest/)
- [NIST IR 8202](https://csrc.nist.gov/pubs/ir/8202/final)
- [RFC 9162](https://datatracker.ietf.org/doc/html/rfc9162)

**Status:** Private Dokumentations- und Architekturgrundlage. Kein bereitgestelltes Blockchain-Netzwerk, Schlüsselmaterial, reale Daten, Smart Contract, unabhängig verwalteter Knoten oder produktiver Nachweis.
