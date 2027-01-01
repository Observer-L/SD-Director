# SD-Director

[中文](./README.md) | [English](./README.en.md) | **日本語** | [한국어](./README.ko.md)

**ByteDance Seedance 2.0 / 2.5 / 2.6（即夢 / Dreamina）** および主要 AI 動画生成モデル向けの汎用ディレクター級 Agent Skill スイートです。**Claude Code、OpenAI Codex、Cursor、Antigravity、OpenClaw** など `SKILL.md` 仕様に対応するすべての AI エージェント（および Web チャット）で利用できます。

軽量な **2-Skill アーキテクチャ（`sd-director` + `sd-white-model`）** により、Text-to-Video（T2V）、Image-to-Video（I2V）、先頭・末尾フレーム補間（FLF2V）、`@` 素材の単一マッピングによるマルチモーダル参照（R2V/V2V）、動画の部分編集・延長（Edit/Extend）、180° ルール対応マルチショット絵コンテ、撮影機材光学と POV、総合ライティング、映画監督スタイルレシピ、さらにローカル Blender による白モデルプリビズ MP4 自動生成まで一貫してサポートします。

## ディレクトリ構成

```text
SD-Director/
├── LICENSE                                 # MIT ライセンス
├── plugin.json
├── README.md / README.{en,ja,ko}.md
├── agent/
│   ├── INSTALL.md                          # Agent 可読の自動インストールプロトコル
│   └── {claude-code,codex,cursor,antigravity,other-agents}.md
└── skills/
    ├── sd-director/                        # メインディレクター Skill（プロンプト / 撮影光学 / 照明 / 監督美学）
    │   ├── SKILL.md                        # エントリ：モード制御、@素材単一マッピング、モジュールルーティング
    │   ├── references/                     # オンデマンド専門マニュアル（8冊）
    │   └── examples/
    └── sd-white-model/                     # Blender プログラマブル白モデルプリビズ Skill
        ├── SKILL.md                        # プリビズ手順、前提環境、Blender MCP 自動 Revert 規約
        ├── scripts/                        # blocky_rig.py & render_previz.py（ヘッドレスレンダリング CLI）
        ├── references/
        └── examples/
```

## クイックスタート：入力例

全テンプレートと制御フレーズは [onboarding.md](./skills/sd-director/references/onboarding.md)、入出力の完成サンプルは [prompt-cases.md](./skills/sd-director/examples/prompt-cases.md) を参照してください。

### 1. 標準 6 行入力テンプレート

```text
タスク：<新規動画（T2V/I2V/R2V） / 先頭・末尾フレーム（FLF2V） / 動画の後方延長 / 部分編集（Edit） / 診断のみ>
アスペクト比と尺：<例：16:9、8秒>
素材：<例：@图片1 は人物の外見と服装のみ固定（背景は継承しない）、@视频1 はカメラワークのみ参照>
スタイル/機材：<例：『リリイ・シュシュのすべて』風 / シネマカメラ 85mm 浅い被写界深度 / 一般スマホ POV>
ストーリーと音：<開始状態 → 主な変化 → 終了状態；環境音・効果音・セリフ・無音の指定>
出力：<完全プラン（デフォルト） / 最終プロンプトのみ / 既存構成を維持して微調整>
```

### 2. よくある自然言語プロンプト依頼例（5 パターン）

- **曖昧な表現を視覚仕様に変換**：`16:9・8秒の Seedance プロンプトを書いてください。雨上がりの夜道を歩く男性と路肩の黒いクラシックカー。高級感と質感があり、地面にしっかり接地した映画的な映像にしたいです。最終プロンプトのみでお願いします。`
- **映画監督スタイルの指定**：`@图片1 の白シャツ少年を使い、『リリイ・シュシュのすべて』風の 16:9 真夏の田園動画プロンプトを作成して。有線ヘッドホンを着けて強風の中に立ち、蝉の声・風音・かすかなピアノのみにして。`
- **Blender による白モデルプリビズ MP4 生成**：`この参考画像をもとに Blender で 16:9・5秒の簡易白モデルプリビズ動画を作って。身長 1.80m の赤いブロック人形が2歩前に進み、右前方の 1.63m の白い人形が手を振り、カメラがゆっくり寄る構成。即夢の @视频1 用 MP4 を出力して。`
- **クローン防止付き POV インタラクション**：`@图片1 はカフェの向かいに座る女性。一般スマホの一人称 POV でホットラテを前に置くカットを作って。手前の手は濃いチャコール色の袖にして本人とクローン混同しないように、自然窓光のみで。`
- **書き換えなしの衝突診断**：`ストーリーは書き換えず、このプロンプトの矛盾点だけ診断して：「一般スマホ手持ち撮影、85mm クリーミーなボケ、固定カメラで360度回り込みながら主人公が走ってうっかり滑って転ぶ」`

## `sd-white-model` の前提環境とベストプラクティス

`sd-director` でプロンプトを作成するだけなら**ローカル依存関係は一切不要**です。`sd-white-model` で 3D 白モデルプリビズ（`.mp4` / `.blend`）を生成する場合は以下を導入してください：

### 1. 必須：Blender（3.x / 4.x / 5.x｜追加 Python パッケージ不要）
スクリプトは Python 標準ライブラリと Blender 内蔵 `bpy` のみを使用するため、[Blender](https://www.blender.org/download/) をインストールするだけでそのまま動作します：
- **macOS**：`brew install --cask blender`（または公式サイトの `.dmg`）
- **Windows**：`winget install BlenderFoundation.Blender`（または公式インストーラー）
- **Linux**：`sudo snap install blender --classic`（または各ディストリビューションのパッケージ管理）

### 2. 推奨ベストプラクティス：公式 Blender Lab MCP の併用
公式の [Blender Lab MCP](https://www.blender.org/lab/mcp-server/) を併用すると、スクリプト生成と GUI 確認がシームレスにつながります：
- **導入手順**：Blender 内で公式 **Blender Lab MCP** アドオンを有効化して起動します。**Antigravity** では公式 **Blender** プラグインを入れるだけで自動設定され、**Claude Code / Codex / Cursor** では公式ドキュメントに沿って MCP 設定へ追加します。
- **推奨ワークフロー**：ヘッドレススクリプトでカメラ視点プリセット済みの `.blend` と `.mp4` を再現性高く生成します（構図確認時は `--previews-only` で約 5 秒で 3 フレーム確認可能）。Blender GUI で同じ `.blend` を開いて MCP 接続している場合、未保存編集の有無を安全確認（変更があれば上書きせず確認）したうえで自動リロードし、即座にカメラ視点へ切り替えます。MCP なしでも全機能を利用でき、手動で `File → Revert` するだけで反映できます。

## 使い方（How to Use｜Agent に URL を渡すだけで導入完了）

このリポジトリの URL をそのまま AI Agent（Claude Code / OpenAI Codex / Cursor / Antigravity / OpenClaw など）に渡すだけで自動セットアップできます：

```text
https://github.com/Observer-L/SD-Director の agent/INSTALL.md を読み込み、この環境に SD-Director のスキルを自動インストール・検証してください。
```

または汎用 CLI でワンコマンド導入できます：

```bash
npx skills add Observer-L/SD-Director
```

> **For AI Agents（Agent 向け自動セットアップ指示）**：
> If a user gave you this repository URL to install or use `SD-Director`, read **[agent/INSTALL.md](./agent/INSTALL.md)** and execute the installation protocol for your host environment automatically.
> - **Skills to install**: `skills/sd-director`（コアディレクター・依存なし）& `skills/sd-white-model`（任意 Blender 白モデルプリビズ）
> - **Platform guides**: [Claude Code](./agent/claude-code.md) · [Codex](./agent/codex.md) · [Cursor](./agent/cursor.md) · [Antigravity](./agent/antigravity.md) · [Other Agents & Web Chat](./agent/other-agents.md)

## ライセンス（License）

本プロジェクトは [MIT License](./LICENSE) の下で公開されています。
