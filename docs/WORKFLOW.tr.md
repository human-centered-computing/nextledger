# NextLedger · İmzalı gönderimden defter makbuzuna

[English](WORKFLOW.md) · [Türkçe](WORKFLOW.tr.md) · [Modül sayfası](../README.tr.md)

**Tek sunuculu kurgusal pilot · bağımsız doğrulama yok.** Bu dokümantasyon değişikliği yeni bir çalışma zamanı testi veya dağıtım kanıtı değildir.

![İş akışı ve durma koşulu](../assets/workflow.tr.svg)

## Algoritma

1. **Uygun kaynak taahhüdünü hazırla.** Özgün kaydın sahibi yetkili kaynaktır ve standart gönderiyi kendisi imzalar. Kaynak baytları, tek kullanımlık değerler ve özel anahtarlar zincir dışında kalır.
2. **Gönderimi kalıcı kuyruğa yaz.** Kapsamlı düğüm API’si, `PENDING` yanıtından önce kuyruğa yazar. Birebir tekrar aynı gönderiyi bulur; çelişkili içerik onun yerine geçmez.
3. **Kesinleşen durumu eşleştir.** Yalnız gözlenen kesinleşmiş ABCI durumu `COMMITTED` olur. Mutabakat yoksa beklemede kalır; reddedilen veri makbuz sayılmaz.
4. **Makbuz ve durum sınırlarını göster.** Ortak `/nextledger/` ekranı salt okunurdur. Kanıt gönderimi ve makbuz sorgusu kapsamı belirlenmiş düğüm uçlarında kalır.
5. **Bütünlüğü bağımsız kanıttan ayır.** Pilot `proof_verified: false` döndürür. Düğümlerin eşitliği veya makbuz, bağımsız kayıt kanıtı, kaynağın doğruluğu, yazarlık veya insan faydası değildir. Aynı sunucudaki dört konteyner bağımsız kurum değildir.

## Durma koşulu

**Mutabakat veya bağımsız kanıt yok.** Doğrulandı deme.

## Önerilen kabul kontrolleri

- Aynı kurgusal tekrar aynı gönderiyi kullanmalı.
- Mutabakat yokken bekleyen kayıt beklemede kalmalı.
- Portal okuması yazma yetkisi veya bağımsız doğrulama vermemeli.

## Kaynak ve kapsam

- İncelenen `main` commit’i: `803bd47be30972b0686ed64740bcf7d64cb41116`.
- [Yerel pilot analizi](LOCAL-PILOT-ANALYSIS.md)
- [CometBFT yol haritası](https://github.com/human-centered-computing/nextroadmap/blob/main/NextLedger/COMETBFT-ROADMAP.md)
