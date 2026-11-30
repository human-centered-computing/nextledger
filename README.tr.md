# NextLedger — Blockchain & Record Integrity

[English](README.md) · [Deutsch](README.de.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md)

## Purpose

NextLedger, NextLife'ın bağımsız ve ortak veri bütünlüğü ve izinli blok zinciri kanıt modülüdür. Yetkilendirilmiş kayıt sürümlerine kriptografik taahhütler bağlayarak bağımsız yönetilen doğrulama alanlarında değişiklik, kayıt zincirinin kesilmesi ve yetkisiz değiştirmeyi tespit etmeyi amaçlar. Kripto para üretmez ve asıl verinin sahibi değildir.

## Record Lifecycle

`Record revision → cryptographic commitment → digital signature → append-only evidence → independent verification`

## Scope

- Sürümlü kayıt taahhütleri, imzalı kanıt zarfları, yalnız ekleme yapılabilen makbuzlar ve kriptografik doğrulama kanıtları oluşturur.
- Yetkili düzeltme, geri çekme veya geçersiz kılma işlemleri önceki kanıta bağlı yeni sürümle tutulur; eski kanıt gizlice üzerine yazılmaz.
- Belgeler ve yapılandırılmış kayıtlar zincir dışında yetkili kaynak modülü, NextData veya NextStorage'da kalır; şifreleme ve saklama politikası uygulanır. Ham kişisel veri, kimlik bilgisi, oy veya ilişkilendirilebilir kişi kimliği zincire yazılmaz. Hash ve üstveri de bağlantı kurmaya izin verebilir; rastgeleleştirilmiş taahhütler ve onaylı asgari üstveri kullanılır.
- Bağımsız doğrulama ve farklı organizasyonların yönetişimi esastır; tek yönetici bütün ağı kontrol ediyorsa bağımsız değişiklik direnci sağlanmaz. Hyperledger Fabric, sürüm, lisans, tehdit ve işletim incelemesi sonrası sentetik pilot için öncelikli izinli blok zinciri adayıdır.
- Bekleyen kayıt, geçerli kesinleşmiş makbuz, geçersiz/çakışan kayıt ve doğrulamanın geçici olarak kullanılamaması ayırt edilir. Kanıt kayıt bütünlüğünü gösterir; ilk verinin gerçekliğini, hukuka uygunluğunu, insan onayını veya insan faydasını tek başına kanıtlamaz.

## Network Topology

Başlangıçta iki mantıksal organizasyon: Harran Üniversitesi ve Human-Centered Computing (HCC). Önerilen sentetik pilot: kurum başına iki SmartBFT orderer, bir peer ve iki kurumun teknik endorsement'ı. Varsayımlar altında bir orderer hatası tolere edilir; bir kurumun tümden kaybı tolere edilmez. Yeni kurumlar sürümlü ve onaylı üyelik yönetimiyle katılabilir. Gerçek kurum katılımı veya çalışan ağ iddiası değildir.

[English specification](docs/NETWORK-TOPOLOGY.md) · [Turkish](docs/NETWORK-TOPOLOGY.tr.md)

## Module Boundaries

NextLedger kriptografik taahhüt, makbuz, doğrulama kanıtı ve yalnız eklemeli sürüm bağlantılarının sahibidir; asıl kayıt, kimlik, yetki kararı veya bağımsız denetim sonucu onun sahipliğinde değildir. NextID/NextRole kimlik/yetkiyi, NextApproval insan kararını, NextAudit bağımsız doğrulamayı, NextLog kısıtlı teknik kayıtları, NextMonitor sağlığı, NextConfig özel kurumsal ayar ve güvenli anahtar referanslarını yönetir. NextCollect, NextContribution, NextResult ve NextApproval uygun kanıt sunabilir. NextVote oy gizliliğini korur; seçmenle ilişkilendirilmiş oylar yerine yalnız onaylı toplu veya ilişkilendirilemez kanıtlar kullanılır.

## References

- [Architecture & evidence contract (English)](docs/ARCHITECTURE.md)
- [Synthetic pilot acceptance plan (English)](docs/SYNTHETIC-PILOT.md)
- [NextLedger](https://github.com/human-centered-computing/nextledger)
- [Framework tanımı](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextLedger/README.tr.md)
- [NextRoadmap analizi](https://github.com/human-centered-computing/nextroadmap/tree/main/NextLedger)
- [Security & Governance](https://github.com/human-centered-computing/nextlife/tree/main/Security-and-Governance)
- [Hyperledger Fabric documentation](https://hyperledger-fabric.readthedocs.io/en/latest/)
- [NIST IR 8202](https://csrc.nist.gov/pubs/ir/8202/final)
- [RFC 9162](https://datatracker.ietf.org/doc/html/rfc9162)

**Status:** Özel dokümantasyon ve mimari temel. Çalışan blok zinciri ağı, anahtar, gerçek veri, akıllı sözleşme, bağımsız yönetilen düğüm veya canlı doğrulanmış kanıt henüz yoktur.
