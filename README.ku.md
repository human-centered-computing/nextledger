[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

# NextLedger — Blockchain û yekparebûna tomarê

[Herikîna kar û algorîtma (Îngilîzî)](docs/WORKFLOW.md)

## Ceribandina sepana herêmî — 2026-12-02

Core ya rast a NextLedger ABCI bi çar girêkên serbixwe yên CometBFT ve girêdayî ye. Her yek API, rêza domdar a danûstandinên îmzekirî û navrûya rewşê ya xwe heye. Îngilîzî standard e; tirkî, almanî û erebî (ji rastê ber bi çepê) dikarin bên bijartin. Hem gihîştina serbixwe hem gihîştina bi NextLife heman sepanê bi kar tînin.
[Analîz](README.md) · [Sazkirin û testên çavdêrîkirî](README.de.md)

Ev ceribandineke sentetîk li ser yek mêvandar e. Bersivên meqbûzan eşkere dibêjin ku kontrola serbixwe ya delîlên krîptografîk maye. Saziyên rast an tomarên çavkanî nehatine girêdan.

## Armanc

NextLedger modula serbixwe û hevpar a yekparebûna tomarê û delîlên blockchaîna destûrdar a NextLife ye. Peymanên krîptografîk bi guhertoyên destûrdar ên tomarê ve girê dide, da ku guherandina sexte, birrîn û guherandina bê destûr di qadên kontrolê yên serbixwe de bên tespîtkirin. Pere dernaxe û ne xwediyê daneyên çavkanî ye.

## Çerxa jiyana tomarê

`Guhertoya tomarê → peymana krîptografîk → îmzeya dîjîtal → delîla tenê lêzêdekirinê → piştrastkirina serbixwe`

## Qada kar

- Peymanên tomarê yên guhertoyî, pakêtên delîlan ên îmzekirî, meqbûzên tenê lêzêdekirinê û delîlên krîptografîk ên piştrastkirinbar çê bike.
- Rastkirinên destûrdar wek guhertoyeke nû ya girêdayî, vekişandin an cîgir parêze; delîlên berê bê gotin nenivîse ser wan.
- Belge û tomarên strûktûrkirî li derveyî zincîrê di modula çavkaniya destûrdar, NextData an NextStorage de bihêle. Depokirina şîfrekirî û ragirtina li gorî siyasetê bi kar bîne. Daneyên kesane yên xav, agahiyên pejirandinê, deng û nasnameyên ku bi kesekî ve tên girêdan li zincîrê nede. Herwiha hash û metadane daneyan dikarin eşkere an girê bidin; peymanên tesadufî û metadaneyên herî kêm ên pejirandî bi kar bîne.
- Piştrastkirina serbixwe û rêvebiriya pir-sazî bi kar bîne. Rêvebirê yekane bi awayekî serbixwe li dijî sextekariyê nayê parastin. CometBFT v0.40.0 berendamê bijartî yê ceribandina sentetîk e bi [Core ya guhertoya sabît](README.tr.md). Fabric vebijarkeke dîrokî dimîne.
- Delîla li bendê, meqbûza derbasdar a tomarkirî, xeletî an nakokî û piştrastkirina neberdest ji hev cuda bike. Delîla serkeftî yekparebûna tomarê nîşan dide, ne rastî, qanûnîbûn, pejirandina mirovî an sûda mirovî ya tomara eslî.

## Topolojiya torê

Çar girêkên piştrastker ên bi heman giraniyê pêşniyar dibin: Zanîngeha Harran (tenê koordînasyon), Zanîngeha Hacettepe, Şaredariya Bajarê Mezin a Şanlıurfa û Almanya Üniversitesi (navê demkî). Sê deng blokê dawî dikin; pêşniyarkerê offline bixweber diguhere. Bi du girêkên serhêl, dawîkirina nû radiweste. Parastina domdar a şandinên li bendê taybetmendiyeke plankirî ye, ne qabiliyeta sepana nimûne ya testê. Girêkên vegeriyayî bi hev re tên hemdemkirin. Tu sazî beşdariyê piştrast nekiriye.

[Taybetmendiya îngilîzî](README.ar.md) · [Tirkî](docs/LOCAL-PILOT-ANALYSIS.md)

## Sînorên modulan

NextLedger ji peymanên delîlê, meqbûz, delîlên piştrastkirinê û referansên guhertoyan ên tenê lêzêdekirinê berpirsiyar e, ne ji tomarên çavkanî, nasname, biryarên destûrê an encamên nirxandina serbixwe. NextID/NextRole aliyên kar nas dikin û maf didin; NextApproval biryarên mirovî tomar dike; NextAudit yekparebûn û pêvajoyê serbixwe piştrast dike; NextLog bûyerên xebatê yên sînorkirî, NextMonitor şopandina rewşê, NextConfig saziyên taybet ên sazî û referansên mifteyên ewle birêve dibe. NextCollect, NextContribution, NextResult û NextApproval dikarin delîlên guncaw bişînin. NextVote veşartîbûna deng biparêze; delîlên komkirî yên pejirandî an bêgirêdan bi kar bîne, ne dengên bi dengdêr ve girêdayî.

## Çavkanî

- [Mîmarî û peymana delîlan (îngilîzî)](docs/LOCAL-DEPLOYMENT.md)
- [Plana pejirandina ceribandina sentetîk (îngilîzî)](https://github.com/human-centered-computing/nextopensource/tree/main/Core/NextLedger-Core)
- [NextLedger](docs/NETWORK-TOPOLOGY.md)
- [Taybetmendiyên çarçoveyê](docs/NETWORK-TOPOLOGY.tr.md)
- [Analîza NextRoadmap](docs/ARCHITECTURE.md)
- [Ewlehî û rêvebirin](docs/SYNTHETIC-PILOT.md)
- [Core ya CometBFT](https://github.com/human-centered-computing/nextledger)
- [Nexşerêya pêkanînê](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextLedger/README.md)
- [Tora testê ya Docker a sentetîk](https://github.com/human-centered-computing/nextroadmap/tree/main/NextLedger)
- [Vebijarka dîrokî Fabric](https://github.com/human-centered-computing/nextlife/tree/main/Security-and-Governance)
- [NIST IR 8202](https://github.com/human-centered-computing/nextopensource/tree/main/Core/NextLedger-Core)
- [RFC 9162](https://github.com/human-centered-computing/nextroadmap/blob/main/NextLedger/COMETBFT-ROADMAP.md)

**Rewş:** Ceribandina sepana sentetîk a xebitandinbar a herêmî. Tomara pejirandina herêmî ya dîrokdar a jorîn bibîne. Amadebûna hilberînê û danîna sazûmanî hîn nehatine piştrastkirin.
