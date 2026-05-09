
#---
# (これ書いたときの状況)
# input_imageで使っていた画像サイズは900x1600
# y座標のオフセットのみで横幅全部使用
# 上に真、下に偽
# input画像は出力された画像から探しに行ってみてください
#---

import cv2

img = cv2.imread('input_image.jpg')

# 1. パラメータの設定
start_y = 35     # 上の画像の切り出し開始位置
offset = 498     # 上と下の画像の間隔 (533 - 35)

# img.shape[0] は画像の高さ (1024)。そこから下の画像の開始位置 (start_y + offset) を引く
h = img.shape[0] - (start_y + offset) 

# 2. 同じ高さ（h）で切り出す
img_top = img[start_y : start_y + h, :]
img_bottom = img[start_y + offset : start_y + offset + h, :]

diff = cv2.absdiff(img_top, img_bottom)

diff_gray = cv2.cvtColor(diff, cv2.COLOR_BGR2GRAY)
_, mask = cv2.threshold(diff_gray, 30, 255, cv2.THRESH_BINARY)
base_gray = cv2.cvtColor(img_bottom, cv2.COLOR_BGR2GRAY)
result = cv2.cvtColor(base_gray, cv2.COLOR_GRAY2BGR)
result[mask > 0] = [0, 0, 255]

cv2.imwrite('diff_result_fixed.jpg', result)
print("完了しました！")