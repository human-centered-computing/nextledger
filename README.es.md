[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

# NextLedger — Blockchain e integridad de registros

[Flujo de trabajo y algoritmo (inglés)](docs/WORKFLOW.md)

## Piloto de aplicación local — 2026-12-02

El núcleo ABCI real de NextLedger está conectado a cuatro nodos CometBFT independientes, cada cual con API propia, cola persistente de transacciones firmadas e interfaz de estado. Inglés por defecto; turco, alemán y árabe (RTL) seleccionables. El acceso independiente y desde NextLife usa la misma aplicación.
[Análisis](README.md) · [Configuración y pruebas observadas](README.de.md)

Es un piloto sintético en un único host. Los recibos indican expresamente que la verificación criptográfica independiente de las pruebas está pendiente. No hay instituciones reales ni registros de origen conectados.

## Propósito

NextLedger es el módulo compartido e independiente de integridad de registros y evidencia mediante blockchain permisionada de NextLife. Vincula compromisos criptográficos a revisiones autorizadas para detectar manipulación, truncamiento y sustitución no autorizada en dominios de verificación controlados por separado. No emite moneda ni posee los datos de origen.

## Ciclo de vida del registro

`Revisión del registro → compromiso criptográfico → firma digital → evidencia de solo anexión → verificación independiente`

## Alcance

- Crear compromisos versionados de registros, sobres de evidencia firmados, recibos de solo anexión y pruebas verificables criptográficamente.
- Conservar las correcciones autorizadas como nueva revisión enlazada, retirada o sustitución; no sobrescribir silenciosamente evidencia previa.
- Mantener documentos y registros estructurados fuera de la cadena, en el módulo de origen autorizado, NextData o NextStorage; almacenar cifrado y conservar solo conforme a la política. Nunca poner datos personales en bruto, credenciales, votos ni identificadores personales vinculables en la cadena. Incluso hashes y metadatos pueden revelar o vincular datos; usar compromisos aleatorizados y metadatos mínimos aprobados.
- Usar verificación independiente y gobernanza entre varias organizaciones. Un único administrador no es independientemente resistente a manipulación. CometBFT v0.40.0 es el candidato elegido para el piloto sintético, con [Core fijado](README.tr.md). Fabric sigue siendo una alternativa histórica.
- Distinguir evidencia pendiente, recibo válido confirmado, invalidez o conflicto y verificación no disponible. Una prueba satisfactoria acredita integridad registrada, no verdad, legalidad, aprobación humana ni beneficio humano del registro original.

## Topología de la red

Se proponen cuatro validadores de igual peso: Universidad de Harran (solo coordinación), Universidad de Hacettepe, Municipalidad Metropolitana de Şanlıurfa y Almanya Üniversitesi (nombre provisional). Tres votos finalizan bloques; un proponente desconectado se sustituye de forma automática. Con dos nodos en línea se detiene la nueva finalidad. La persistencia de envíos pendientes es una función de producto prevista, no del ejemplo de prueba. Los nodos que regresan se sincronizan. Ninguna institución ha confirmado su participación.

[Especificación en inglés](README.ar.md) · [Turco](docs/LOCAL-PILOT-ANALYSIS.md)

## Límites entre módulos

NextLedger gestiona compromisos, recibos, pruebas de verificación y referencias de solo anexión a revisiones; no registros de origen, identidades, decisiones de autorización ni conclusiones de auditoría independiente. NextID/NextRole identifican y autorizan actores; NextApproval registra decisiones humanas; NextAudit verifica independientemente integridad y proceso; NextLog aporta eventos operativos restringidos; NextMonitor sigue el estado; NextConfig contiene parámetros institucionales privados y referencias a claves seguras. NextCollect, NextContribution, NextResult y NextApproval pueden enviar evidencia elegible. NextVote debe preservar el secreto del voto; utilizar evidencia agregada aprobada o no vinculable, nunca votos ligados a votantes.

## Referencias

- [Arquitectura y contrato de evidencias (inglés)](docs/LOCAL-DEPLOYMENT.md)
- [Plan de aceptación del piloto sintético (inglés)](https://github.com/human-centered-computing/nextopensource/tree/main/Core/NextLedger-Core)
- [NextLedger](docs/NETWORK-TOPOLOGY.md)
- [Especificación del marco](docs/NETWORK-TOPOLOGY.tr.md)
- [Análisis en NextRoadmap](docs/ARCHITECTURE.md)
- [Seguridad y gobernanza](docs/SYNTHETIC-PILOT.md)
- [Core de CometBFT](https://github.com/human-centered-computing/nextledger)
- [Hoja de ruta de implementación](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextLedger/README.md)
- [Red de pruebas sintética en Docker](https://github.com/human-centered-computing/nextroadmap/tree/main/NextLedger)
- [Alternativa histórica de Fabric](https://github.com/human-centered-computing/nextlife/tree/main/Security-and-Governance)
- [NIST IR 8202](https://github.com/human-centered-computing/nextopensource/tree/main/Core/NextLedger-Core)
- [RFC 9162](https://github.com/human-centered-computing/nextroadmap/blob/main/NextLedger/COMETBFT-ROADMAP.md)

**Estado:** piloto local sintético de aplicación ejecutable. Consulta el registro fechado de aceptación local anterior; la preparación para producción y el despliegue institucional siguen sin verificarse.
