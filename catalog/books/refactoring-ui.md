---
id: refactoring-ui
status: adopted
confirmed_on: 2026-12-08
editions:
  - lang: en
    edition: null
    title: "Refactoring UI"
    authors: ["Adam Wathan", "Steve Schoger"]
    publisher: null
    year: 2018
    reference: true
    formats: []
---

# Refactoring UI

## 概要

非デザイナー向けに、余白・階層・色などの視覚設計の実務原則を説く本。UI/UX 軸の例外枠。

## 判定

UI/UX 軸の例外枠として採用した（2026-11-19 判定）。

## 書誌メモ

著者直販のため publisher は null とした。紙版の存在は確認できず、電子版（PDF）のISBNも未確認のため formats は空とした。ISBNが存在しないと断定できる一次情報もない。
日本語版は確認できていない。
Open Library OL31679681M、Work OL23977983W。LCCN・OCLCは未確認。
書誌情報は2026-12-08に出版社ページ等で確認した。
目次の出典: https://refactoringui.com/

## 目次 (en)

英語版（self-published, 2018）の目次。出典は公式サイトの Full table of contents。

- 1. Starting from Scratch
  - Start with a feature, not a layout
  - Detail comes later
  - Don’t design too much
  - Choose a personality
  - Limit your choices
- 2. Hierarchy is Everything
  - Not all elements are equal
  - Size isn’t everything
  - Don’t use grey text on colored backgrounds
  - De-emphasize to emphasize
  - Labels are a last resort
  - Separate visual hierarchy from document hierarchy
  - Balance weight and contrast
  - Semantics are secondary
- 3. Layout and Spacing
  - Start with too much white space
  - Establish a spacing and sizing system
  - You don’t have to fill the whole screen
  - Grids are overrated
  - Relative sizing doesn’t scale
  - Avoid ambiguous spacing
- 4. Designing Text
  - Establish a type scale
  - Use good fonts
  - Keep your line length in check
  - Baseline, not center
  - Line-height is proportional
  - Not every link needs a color
  - Align with readability in mind
  - Use letter-spacing effectively
- 5. Working with Color
  - Ditch hex for HSL
  - You need more colors than you think
  - Define your shades up front
  - Don’t let lightness kill your saturation
  - Greys don’t have to be grey
  - Accessible doesn’t have to mean ugly
  - Don’t rely on color alone
- 6. Creating Depth
  - Emulate a light source
  - Use shadows to convey elevation
  - Shadows can have two parts
  - Even flat designs can have depth
  - Overlap elements to create layers
- 7. Working with Images
  - Use good photos
  - Text needs consistent contrast
  - Everything has an intended size
  - Beware user-uploaded content
- 8. Finishing Touches
  - Supercharge the defaults
  - Add color with accent borders
  - Decorate your backgrounds
  - Don’t overlook empty states
  - Use fewer borders
  - Think outside the box
- 9. Leveling Up
  - Leveling up

## 目次 (ja)

目次 (en) の日本語訳。主張層の参照には使わない。

- 1. ゼロから始める
  - レイアウトではなく機能から始める
  - 細部は後回し
  - デザインしすぎない
  - 個性を選ぶ
  - 選択肢を絞る
- 2. 階層がすべて
  - すべての要素は等しくない
  - サイズがすべてではない
  - 色付き背景に灰色の文字を使わない
  - 強調するために弱める
  - ラベルは最後の手段
  - 視覚的階層と文書の階層を分ける
  - 太さとコントラストのバランスを取る
  - 意味論は二の次
- 3. レイアウトと余白
  - 余白を多すぎるくらいから始める
  - 余白とサイズの体系を決める
  - 画面全体を埋める必要はない
  - グリッドは過大評価されている
  - 相対サイズはスケールしない
  - 曖昧な余白を避ける
- 4. テキストをデザインする
  - 文字サイズのスケールを決める
  - 良いフォントを使う
  - 行長を抑える
  - 中央ではなくベースラインに揃える
  - 行の高さは比例する
  - すべてのリンクに色が必要なわけではない
  - 読みやすさを考えて揃える
  - 字間を効果的に使う
- 5. 色を扱う
  - hex を捨てて HSL を使う
  - 思っているより多くの色が必要
  - シェードを最初に定義する
  - 明度で彩度を殺さない
  - 灰色は灰色でなくてもよい
  - アクセシブルは醜いという意味ではない
  - 色だけに頼らない
- 6. 奥行きを作る
  - 光源を模倣する
  - 影で高さを伝える
  - 影は2つの部分を持ちうる
  - フラットなデザインでも奥行きを持てる
  - 要素を重ねてレイヤーを作る
- 7. 画像を扱う
  - 良い写真を使う
  - テキストには一貫したコントラストが必要
  - すべてに意図されたサイズがある
  - ユーザーがアップロードしたコンテンツに注意する
- 8. 仕上げ
  - デフォルトを強化する
  - アクセントボーダーで色を加える
  - 背景を装飾する
  - 空状態を見落とさない
  - ボーダーを減らす
  - 既成概念にとらわれず考える
- 9. レベルアップする
  - レベルアップする

### 注記

注記: 9つのまとまり（部相当）の下に全50章（節相当）を列挙している。公式サイトは下位項目を chapters と呼ぶ。

## 章ごとの主張要約

章への対応付けが確認できた章だけ要約する。対応付けが無い章は（未確認）とし、抽出器が処理する。


### 1. ゼロから始める

レイアウトではなく機能から始め、詳細は後回しにする。パーソナリティを1つ決め、余白・文字・色・影の選択肢を事前に決めたシステムに制限して選ぶ。

### 2. 階層がすべて

重要度を見た目の強さに対応させ、サイズだけでなく太さと色の濃淡で階層を作る。重要でないものを弱めることで重要なものを立て、ラベルは最後の手段とする。

### 3. レイアウトと余白

余白は多過ぎる状態から始めて減らし、間隔とサイズは知覚できる差のあるスケールからのみ選ぶ。関連は近く無関係は遠く置き、あいまいな余白を避ける。

### 4. テキストをデザインする

フォントサイズは手で選んだタイプスケールから選び、行長を抑え行間を比例させて読みやすくし、異なるサイズの並びは中央ではなくベースラインで揃える。

### 5. 色を扱う

色は16進数ではなくHSLで扱い、主要色・グレー・意味色の明暗段階を画面を作る前に定義する。明暗を変える際は彩度も調整し、色だけに意味を頼らない。

### 6. 奥行きを作る

光源を1つ（上）に決め、影で要素の高さを表す。影は大きな柔らかい環境影と小さな濃い直接影の2層に分け、高さの段階は少数の影スケールに固定する。

### 7. 画像を扱う

写真・アイコン・スクリーンショットは意図された表示サイズで扱い、画像上の文字はコントラストを保ち、ユーザー投稿物は形を固定した容器で制御する。

### 8. 仕上げ

既定の箇条書き記号や空状態など見落とされがちな細部を作り込み、境界線は影・背景色・余白で代替して減らす。仕上げの積み重ねで画面の完成度を上げる。

### 9. レベルアップする

（未確認）
