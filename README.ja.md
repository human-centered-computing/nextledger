[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

# NextLedger — ブロックチェーンと記録の完全性

[ワークフローとアルゴリズム（英語）](docs/WORKFLOW.md)

## ローカルアプリのパイロット — 2026-12-02

実際の NextLedger ABCI コアが独立した4台の CometBFT ノードに接続された。各ノードに独立した API、永続化された署名付きトランザクションのキュー、状態表示がある。既定は英語で、トルコ語、ドイツ語、アラビア語（右から左）も選べる。単独アクセスと NextLife からのアクセスには同じアプリを使う。
[分析](README.md) · [セットアップと観察した試験](README.de.md)

単一ホストでの合成データを用いるパイロットである。受領証の応答には独立した暗号学的証明の検証が未実施と明記する。実際の機関や原記録は接続していない。

## 目的

NextLedger は NextLife の独立した共有記録完全性・許可型ブロックチェーン証拠モジュール。許可された記録改訂に暗号コミットメントを固定し、独立管理された検証ドメイン間で改ざん、切り詰め、無許可の置換を検出できるようにする。通貨の発行や元データの所有は行わない。

## 記録のライフサイクル

`記録の改訂 → 暗号コミットメント → 電子署名 → 追記専用の証拠 → 独立検証`

## 対象範囲

- 記録の版付きコミットメント、署名入り証拠エンベロープ、追記専用の受領証、暗号学的に検証可能な証明を作成する。
- 承認された訂正はリンク付きの新改訂、撤回または置換として残す。従来の証拠を黙って上書きしない。
- 実際の文書と構造化データは許可された元モジュール、NextData、または NextStorage のオフチェーン領域に保存し、方針で認められた暗号化保存と保持を用いる。生の個人データ、認証情報、投票、個人に結び付く識別子をチェーンに記録しない。ハッシュやメタデータでも露出や関連付けが起こり得るため、乱数化コミットメントと承認済みの最小メタデータを使う。
- 独立検証と複数組織によるガバナンスを用いる。管理者一人では独立した耐改ざん性は確保できない。合成パイロットの候補は CometBFT v0.40.0 で、[版固定の Core](README.tr.md)を用いる。Fabric は過去の代替案として残す。
- 証拠の処理待ち、有効な確定受領証、無効または競合、検証不能を区別する。検証が成功しても記録の完全性を示すだけで、真実性、適法性、人の承認、人への便益は証明しない。

## ネットワーク構成

同じ重みの4検証者としてハラン大学（調整のみ）、ハジェテペ大学、シャンルウルファ大都市自治体、Almanya Üniversitesi（仮称）を提案する。3票でブロックが確定し、オフラインの提案者は自動で交代する。オンラインが2ノードのとき新規確定が停止する。保留中の送信の永続化は製品の計画機能であり、試験用サンプルの能力ではない。戻ったノードは同期する。参加を確約した機関はない。

[英語仕様](README.ar.md) · [トルコ語](docs/LOCAL-PILOT-ANALYSIS.md)

## モジュール間の境界

NextLedger はコミットメント、受領証、検証証明、追記専用の版参照を担当し、原記録、本人情報、認可判断、独立監査の結論は扱わない。NextID/NextRole が行為者の識別と認可を行い、NextApproval が人の決定を記録し、NextAudit が完全性と手順を独立に検証する。NextLog は制限された運用イベント、NextMonitor は健全性の監視、NextConfig は非公開の機関設定とセキュアな鍵参照を扱う。NextCollect、NextContribution、NextResult、NextApproval は適格な証拠を提出できる。NextVote は投票の秘密を守り、承認済みの集約またはリンク不能の証拠を使い、投票者と結び付く票は用いない。

## 参考資料

- [アーキテクチャと証拠の契約（英語）](docs/LOCAL-DEPLOYMENT.md)
- [合成パイロットの受け入れ計画（英語）](https://github.com/human-centered-computing/nextopensource/tree/main/Core/NextLedger-Core)
- [NextLedger](docs/NETWORK-TOPOLOGY.md)
- [フレームワーク仕様](docs/NETWORK-TOPOLOGY.tr.md)
- [NextRoadmap の分析](docs/ARCHITECTURE.md)
- [セキュリティとガバナンス](docs/SYNTHETIC-PILOT.md)
- [CometBFT Core](https://github.com/human-centered-computing/nextledger)
- [実装ロードマップ](https://github.com/human-centered-computing/nextlife-framework/blob/main/NextLedger/README.md)
- [合成 Docker テストネット](https://github.com/human-centered-computing/nextroadmap/tree/main/NextLedger)
- [以前の代替案 Fabric](https://github.com/human-centered-computing/nextlife/tree/main/Security-and-Governance)
- [NIST IR 8202](https://github.com/human-centered-computing/nextopensource/tree/main/Core/NextLedger-Core)
- [RFC 9162](https://github.com/human-centered-computing/nextroadmap/blob/main/NextLedger/COMETBFT-ROADMAP.md)

**状況：**実行可能な合成データによるローカルアプリのパイロット。上記の日付入りローカル受け入れ記録を参照。本番運用準備と機関での導入は未検証。
