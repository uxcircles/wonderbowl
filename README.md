# Wonderbowl! 概念官網（UX CIRCLES 非官方概念設計）

Wonderbowl 是 Loughborough Baxter Gate 16 號的台灣小館。店家目前沒有自己的網站，這是 UX CIRCLES 做的**非官方概念設計**，每頁頂部都有概念標示，並設定 `noindex` 和 `robots.txt`，不會跟店家自己的 Google 商家頁搶搜尋結果。

- 英文：`/`　繁體中文：`/zh/`
- 頁面：首頁 `index.html`、菜單 `menu.html`、`404.html`

## 如何修改

1. 文字、菜色、營業時間都在 `_build/pages.py`（英文和中文並排寫成 `L(english, 中文)`）。
2. `python3 _build/pages.py` 重建 HTML。
3. 改了中文字以後執行 `python3 _build/fonts.py`，重新子集化中文字型（Noto Sans TC、粉圓 Huninn）。
4. 改了 CSS/JS 就把 `pages.py` 裡的 `V` 加一，手機才不會讀到舊檔。

## 設計概念

- **標誌元素**：店面毛玻璃窗上直排的 `rice / noodles / sushi / snacks`，以及招牌 logo 裡那個裝著紅色「正」字的碗（Wonderb**o**wl! 的 o）。
  - 首頁首屏就是那扇窗：左片毛玻璃放標題，右片是清楚的菜色俯拍，四條直排字像窗上貼的字。
  - 菜單頁依照窗上的四欄分成 飯／麵／壽司／小吃，每欄標題也直排。
  - 「正」字碗用在 logo、favicon、地圖圖釘、空白菜色圖和 404（「這一碗是空的」）。
- **首屏版型**：`document-object`（店家世界裡的物件：店面窗戶）。其他台灣餐廳概念站（BAOBAO 全幅深色照、Tiger Bites Pig 大字壓照片、S'MORE 拼貼、Yum Yum Bites 夜市綠）都沒有用過。
- **字體**：Baloo 2 ExtraBold（標題，接近招牌的圓胖字）、jf 粉圓 Huninn（中文標題，台灣字型）、Albert Sans + Noto Sans TC（內文，17px）。
- **配色**：招牌藍 `#1b5ec7`、正字紅 `#cf2e28`、毛玻璃白 `#eef2f6`、窗框鋼灰 `#c5ced8`、桌面深灰 `#26282c`。相似度檢查提到紅色接近 Tiger Bites Pig、深藍接近 Ciao Bella；兩個顏色都直接取自店家招牌，所以保留。
- **標題**：EN「Taiwanese bowls, the 正 kind」／中文「一碗正港台灣味」。

## 資料來源與待店家確認

| 資料 | 來源 |
| --- | --- |
| 地址、電話 07394 079586、Google 4.9 分 | Google 商家頁（經 ExplorerEats 轉載，2026 年 3 月） |
| 營業時間：週一至週五 16:30–21:30、週六 11:30–21:30、週日公休 | Google 商家頁（經 ExplorerEats） |
| 「台灣菜單，內用外帶，可直接來店」 | Love Loughborough 商家目錄 |
| 日式咖哩、拉麵、壽司、韓式辣炸雞 | Deliveroo 店家介紹 |
| 食品衛生評級 5（2026-02-09） | Food Standards Agency / Charnwood Borough Council |

**待確認**：

- 菜名是依照片和評論寫的描述性名稱（例如「肉燥麵」「鮭魚波奇碗」），需要對照店家真正的菜單名稱和**價格**（Deliveroo 頁面無法自動讀取，所以網站上沒放價格）。
- Love Loughborough 目錄寫的是「午餐到 14:30、16:30–21:00」，跟 Google 的時間不一樣；網站採用 Google 的版本。
- 地圖圖釘位置是依郵遞區號和門牌估計的。步行時間來自 routing.openstreetmap.de：火車站 14 分鐘、Market Place 3 分鐘。

## 圖片來源

所有照片都是店家自己的，取自 Wonderbowl 的 Google 地圖商家相片（經 ExplorerEats 頁面轉載）和 Love Loughborough 目錄。店家要求的話會替換或移除。

| 檔案 | 內容 | 來源 |
| --- | --- | --- |
| `spread.webp`、`b-*.webp`（從同一張裁切） | 菜色俯拍 | Google 商家相片 / explorereats.com/restaurants/wonderbowl |
| `beef-noodle.webp` | 牛肉麵 | 同上 |
| `chicken-1.webp`、`chicken-2.webp` | 鹽酥雞 | 同上 |
| `fridge.webp` | 飲料冰箱 | 同上 |
| `shopfront.webp` | 店面 | loveloughborough.co.uk 商家目錄 |

地圖：MapLibre GL JS（BSD）＋ OpenFreeMap 圖磚，© OpenStreetMap contributors。

---
非官方概念設計：[UX CIRCLES](https://ux-circles.com/restaurants)
