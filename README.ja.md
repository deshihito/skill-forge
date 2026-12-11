# skill-forge

再利用可能なスキルを設計・執筆・検証し、素のエージェントがゼロショットで再現できる水準に仕上げるためのエージェントスキル。

[English](README.md)

## ゲート

1. **母集団とカバレッジ** — 対象・入力・操作・例外を先に全件列挙し、カバレッジ表で各セルを「対応」か「対象外（理由付き）」にする
2. **4層構造** — 定義 / 手順 / ツール / 検証 を分離する
3. **汎化** — 規則は種別・スキーマ・フィールドで書き、個別ケースの分岐を持たない。未見の母集団メンバーは同じスキーマで処理できるか、検出して大きく失敗する
4. **ゼロショット試行** — 素のエージェントにスキルだけで作業させ、欠陥を記録して直す

## 構成

- `SKILL.md` — 本体
- `references/` — coverage / structure / generalization / zero-shot / templates
- `scripts/check_skill.py` — 決定論チェッカー（構成、skill.yaml との整合、文字数、参照リンク、秘密情報と禁止固有名詞の走査）
- `examples/minimal-skill/` — チェッカーを通る最小のスキル
- `tests/` — チェッカーのテスト

## 使い方

スキルとして読み込ませ、新規スキルの作成や既存スキルの改修時に従う。チェッカーは単体でも使える：

```
python3 scripts/check_skill.py <skill-folder>
python3 scripts/check_skill.py examples/minimal-skill
python3 -m unittest discover -s tests
```

変更の出し方は [CONTRIBUTING.md](CONTRIBUTING.md)、変更履歴は [CHANGELOG.md](CHANGELOG.md) を参照。

## ライセンス

未定。ライセンスファイルが入るまでは all rights reserved。再利用したい場合は issue を立ててください。
