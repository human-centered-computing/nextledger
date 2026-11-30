# NextLedger — Blockchain & Record Integrity

[English](README.md) · [Deutsch](README.de.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md)

## Purpose

NextLedger وحدة مستقلة ومشتركة لإثبات سلامة السجلات عبر سلسلة كتل ذات أذونات ضمن NextLife. تربط الالتزامات التشفيرية بإصدارات السجلات المصرح بها بهدف كشف التلاعب والاقتطاع والاستبدال غير المصرح به في مجالات تحقق تديرها جهات مستقلة. لا تصدر عملة ولا تملك البيانات المصدرية.

## Record Lifecycle

`Record revision → cryptographic commitment → digital signature → append-only evidence → independent verification`

## Scope

- إنشاء التزامات مشفرة ذات إصدارات وأغلفة أدلة موقعة وإيصالات قابلة للإلحاق فقط وأدلة تشفيرية قابلة للتحقق.
- تسجيل التصحيحات أو السحب أو الاستبدال المصرح بها كإصدار جديد مرتبط؛ وعدم الكتابة فوق الأدلة السابقة خفية.
- إبقاء المستندات والسجلات المنظمة خارج السلسلة في الوحدة المصدرية أو NextData أو NextStorage مع تشفير وسياسة احتفاظ. عدم وضع بيانات شخصية خام أو بيانات اعتماد أو أصوات أو معرفات أشخاص قابلة للربط على السلسلة. قد تكشف التجزئات والبيانات الوصفية المعلومات أيضًا؛ تستخدم التزامات عشوائية وبيانات وصفية دنيا معتمدة.
- التحقق المستقل والحوكمة متعددة المؤسسات؛ تحكم مسؤول واحد بالشبكة لا يحقق مقاومة مستقلة للتلاعب. Hyperledger Fabric هو المرشح المفضل لتجربة اصطناعية مأذونة بعد مراجعة الإصدار والترخيص والتهديدات والتشغيل.
- التمييز بين الدليل المعلق والإيصال الصحيح المؤكد والتعارض أو عدم الصلاحية وتعذر التحقق. إثبات السلامة لا يثبت حقيقة السجل أو مشروعيته أو الموافقة البشرية أو المنفعة البشرية.

## Network Topology

المنظمتان المنطقيتان الأوليتان هما جامعة حران وHuman-Centered Computing (HCC). تقترح التجربة الاصطناعية أربعة Orderers بنظام SmartBFT (اثنان لكل منظمة) وPeer واحد لكل منظمة وتأييد المنظمتين. يمكن تحمل عطل Orderer واحد وفق الافتراضات، وليس تعطل منظمة كاملة. تنضم المؤسسات الأخرى وفق حوكمة عضوية معتمدة ومُرقمة الإصدارات. هذا تصميم وليس مشاركة مؤسسية مؤكدة أو شبكة منشورة.

[English specification](docs/NETWORK-TOPOLOGY.md) · [Turkish](docs/NETWORK-TOPOLOGY.tr.md)

## Module Boundaries

تملك NextLedger الالتزامات التشفيرية والإيصالات وأدلة التحقق ومراجع الإصدارات القابلة للإلحاق فقط، لا السجلات المصدرية أو الهوية أو قرارات التفويض أو نتائج التدقيق المستقل. يدير NextID/NextRole الهوية والصلاحيات، وNextApproval القرارات البشرية، وNextAudit التحقق المستقل، وNextLog الأحداث التشغيلية المقيدة، وNextMonitor حالة الخدمات، وNextConfig الإعدادات الخاصة ومراجع المفاتيح الآمنة. يمكن لوحدات NextCollect وNextContribution وNextResult وNextApproval إرسال الأدلة المناسبة. يحافظ NextVote على سرية الاقتراع باستخدام أدلة مجمعة معتمدة أو غير قابلة للربط فقط.

## References

- [Architecture & evidence contract (English)](docs/ARCHITECTURE.md)
- [Synthetic pilot acceptance plan (English)](docs/SYNTHETIC-PILOT.md)
- [NextLedger](https://github.com/human-centered-computing/nextledger)
- [مواصفات إطار العمل](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextLedger/README.ar.md)
- [تحليل NextRoadmap](https://github.com/human-centered-computing/nextroadmap/tree/main/NextLedger)
- [Security & Governance](https://github.com/human-centered-computing/nextlife/tree/main/Security-and-Governance)
- [Hyperledger Fabric documentation](https://hyperledger-fabric.readthedocs.io/en/latest/)
- [NIST IR 8202](https://csrc.nist.gov/pubs/ir/8202/final)
- [RFC 9162](https://datatracker.ietf.org/doc/html/rfc9162)

**Status:** أساس خاص للتوثيق والبنية. لا توجد شبكة سلسلة كتل منشورة أو مفاتيح أو بيانات حقيقية أو عقد ذكي أو عقد مستقلة الإدارة أو دليل إنتاجي مثبت.
