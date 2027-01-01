# SD-Director

[中文](./README.md) | [English](./README.en.md) | **日本語** | [한국어](./README.ko.md)

**ByteDance Seedance 2.0 / 2.5 / 2.6（即夢 / Dreamina）** および主要 AI 動画生成モデル向けの汎用ディレクター級 Agent Skill スイートです。**Claude Code、OpenAI Codex、Cursor、Antigravity、OpenClaw** など `SKILL.md` 仕様に対応するすべての AI エージェント（および Web チャット）で利用できます。

軽量な **2-Skill アーキテクチャ（`sd-director` + `sd-white-model`）** により、Text-to-Video（T2V）、Image-to-Video（I2V）、先頭・末尾フレーム補間（FLF2V）、`@` 素材の単一マッピングによるマルチモーダル参照（R2V/V2V）、動画の部分編集・延長（Edit/Extend）、180° ルール対応マルチショット絵コンテ、撮影機材光学と POV、総合ライティング、映画監督スタイルレシピ、さらにローカル Blender による白モデルプリビズ MP4 自動生成まで一貫してサポートします。

## ディレクトリ構成

```text
seedance-prompt-skill/
├── .gitignore
├── LICENSE                                 # MIT ライセンス
├── plugin.json                             # "name": "sd-director"
├── README.md                               # 中国語 README（デフォルト）
├── README.en.md                            # 英語 README
├── README.ja.md                            # 日本語 README
├── README.ko.md                            # 韓国語 README
└── skills/
    ├── sd-director/                        # メインディレクター Skill（プロンプト・撮影・照明・監督スタイルを統合しオンデマンド読込）
    │   ├── SKILL.md                        # エントリ：モード制御、7要素/絵コンテ/Edit、@素材単一マッピング規約、モジュールルーティング
    │   ├── references/                     # オンデマンド参照マニュアル
    │   │   ├── omni-reference.md           # @画像/@動画/@音声 単一マッピング、I2V/V2V/R2V/FLF2V/Edit/Extend
    │   │   ├── pitfalls.md                 # 破綻防止ワード、4つの物理鉄則、曖昧表現→視覚語変換表
    │   │   ├── storyboard.md               # 複数人立ち位置表、180° イマジナリーライン維持、カット分割目安
    │   │   ├── camera-optics.md            # ショットサイズ、開始→終了カメラワーク、機材光学プロファイル、焦点距離・被写界深度
    │   │   ├── pov-handheld.md             # 一人称 POV、手持ちドキュメンタリー、自撮り POV、クローン防止ルール
    │   │   ├── lighting.md                 # 自然光・映画照明・スタジオ光、自動露出変化、レンズフレア、紀実反人工光ルール
    │   │   ├── director-styles.md          # 8大監督・映画美学レシピ（リリイ・シュシュ/岩井俊二/是枝裕和/ウォン・カーウァイ/新海誠/ウェス・アンダーソン/ヴィルヌーヴ/フィンチャー）
    │   │   └── onboarding.md               # 利用ガイド、入力テンプレート3種、制御フレーズ早見表
    │   └── examples/                       # 重複整理済みの実践サンプル集
    │       ├── prompt-cases.md             # EC商品・カメラワーク転写・マルチショット・監督風・FLF2V・Edit/Extend・診断事例
    │       └── pov-templates.md            # POV 実践テンプレート8種（手持ち紀実・自撮り・クローン防止）
    └── sd-white-model/                     # 独立 Blender プログラマブル白モデルプリビズ Skill（ローカル Blender が必要）
        ├── SKILL.md                        # Coding Agent による画像/テキスト→ブロック人形プリビズ MP4 生成ワークフロー
        ├── scripts/
        │   ├── blocky_rig.py               # パラメトリック関節ブロック人形ライブラリ（身長/色/正面マーカー/動作/小道具）
        │   └── render_previz.py            # JSON 駆動ヘッドレスレンダリング CLI（H.264 MP4 + 3フレーム確認画像 + .blend 出力）
        ├── references/
        │   └── blender-previz-guide.md     # JSON Spec 仕様、座標規約、参考画像→3D配置のコツ、Seedance @视频1 連携記述
        └── examples/
            └── scene-specs.md              # そのまま実行できるシーン Spec 4種とカスタム Python スクリプト例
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

## 各種 Agent での使い方（How to Use）

まずリポジトリをローカルにクローンします（または下の汎用 CLI でワンコマンド導入できます）：

```bash
git clone https://github.com/Observer-L/seedance-prompt-skill.git ~/sd-director
```

### 方法 1：Agent Skills 汎用 CLI で一括インストール（Claude Code / Codex / Cursor / Windsurf 等に対応）

```bash
npx skills add Observer-L/seedance-prompt-skill
```

### 方法 2：Claude Code

グローバル `~/.claude/skills/` またはプロジェクトの `.claude/skills/` にシンボリックリンク（またはコピー）を配置します：

```bash
mkdir -p ~/.claude/skills
ln -s ~/sd-director/skills/sd-director ~/.claude/skills/sd-director
ln -s ~/sd-director/skills/sd-white-model ~/.claude/skills/sd-white-model
```

新しいセッションを開いて自然言語で依頼するか、`/sd-director` で明示的に呼び出せます。

### 方法 3：OpenAI Codex CLI

Codex はグローバル `~/.codex/skills/` およびプロジェクトの `.agents/skills/` を自動検出します：

```bash
mkdir -p ~/.codex/skills
ln -s ~/sd-director/skills/sd-director ~/.codex/skills/sd-director
ln -s ~/sd-director/skills/sd-white-model ~/.codex/skills/sd-white-model
```

### 方法 4：Cursor

Cursor はグローバル `~/.cursor/skills/` およびプロジェクトの `.cursor/skills/`（または `.agents/skills/`）に対応しています：

```bash
mkdir -p ~/.cursor/skills
ln -s ~/sd-director/skills/sd-director ~/.cursor/skills/sd-director
ln -s ~/sd-director/skills/sd-white-model ~/.cursor/skills/sd-white-model
```

### 方法 5：Antigravity

`~/.gemini/config/skills.json` に親ディレクトリ `skills` を登録すると、2 つの Skill が自動的に認識されます：

```json
{
  "entries": [
    {
      "path": "~/sd-director/skills"
    }
  ]
}
```

または `~/.gemini/config/skills/` へ個別にシンボリックリンクを作成します：

```bash
mkdir -p ~/.gemini/config/skills
ln -s ~/sd-director/skills/sd-director ~/.gemini/config/skills/sd-director
ln -s ~/sd-director/skills/sd-white-model ~/.gemini/config/skills/sd-white-model
```

### 方法 6：その他の Agent（OpenClaw / Windsurf / Cline / Copilot）および Web チャット

- **Agent Skills 互換ツール**：`skills/sd-director` と `skills/sd-white-model` を各ツールのスキルディレクトリ（通常 `.agents/skills/` または専用 `skills/`）に配置してください。
- **Web 版 LLM（ChatGPT Projects / Claude Projects / Gemini Gems）**：[skills/sd-director/SKILL.md](./skills/sd-director/SKILL.md) をシステム指示として設定し、必要な `skills/sd-director/references/` ファイルをプロジェクト知識としてアップロードして利用できます。

> **Blender について**：`sd-director` でプロンプト作成のみ行う場合、ローカル依存関係は一切不要です。`sd-white-model` で白モデルプリビズ MP4 をレンダリングする場合のみ、ローカル環境に [Blender](https://www.blender.org/)（3.x / 4.x / 5.x 対応）をインストールしてください。

## ライセンス（License）

本プロジェクトは [MIT License](./LICENSE) の下で公開されています。
