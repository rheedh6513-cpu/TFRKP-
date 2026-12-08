# 제미나이 사진 오른쪽 아래 별 로고를 지운다: 구석에서 주변보다 밝은 덩어리를 찾아 cv2.inpaint 로 메운다.
# python3 tools/ahn_cab/logo.py 원본 이름  ->  tools/ahn_cab/photos/src_이름.png
import sys, os, cv2, numpy as np
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
im = cv2.imread(sys.argv[1]); h, w = im.shape[:2]
x0, y0 = int(w * 0.86), int(h * 0.86); reg = im[y0:, x0:].astype(np.float32)
g = cv2.cvtColor(im[y0:, x0:], cv2.COLOR_BGR2GRAY).astype(np.float32)
bg = np.median(g)	# 구석 전체의 보통 밝기 (로고는 작아서 중앙값에 안 걸린다)
mm = ((g - bg) > 25).astype(np.uint8) * 255
mm = cv2.morphologyEx(mm, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); mm = cv2.dilate(mm, np.ones((15, 15), np.uint8))
full = np.zeros((h, w), np.uint8); full[y0:, x0:] = mm
cv2.circle(full, (int(w * 0.933), int(h * 0.931)), int(w * 0.05), 255, -1)	# 로고 자리(오른쪽 아래 고정)는 늘 메운다: 흰 옷 위에서는 밝기 차이로 못 찾는다
cv2.imwrite(R + f'tools/ahn_cab/photos/src_{sys.argv[2]}.png', cv2.inpaint(im, full, 9, cv2.INPAINT_TELEA))
cv2.imwrite('/tmp/logo_check.png', cv2.inpaint(im, full, 9, cv2.INPAINT_TELEA)[int(h * 0.8):, int(w * 0.8):])
