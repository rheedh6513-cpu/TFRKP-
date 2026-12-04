# 초상화 비율 (2026-12-05 사용자가 준 156x210 배치표 "비율"):
#   비움 0~10, 머리카락 10~42, 얼굴 42~132 (가로 약 24~132), 목 132~185, 옷 185~210.
# 사진에서 얼굴을 찾아(OpenCV 정면 얼굴) 얼굴 상자가 표의 얼굴 칸에 오도록 잘라 156x210 으로 줄인다.
# 얼굴 상자(눈썹 위~턱)의 위를 FACE_TOP, 아래를 FACE_BOT 에, 가운데를 가로 78 에 맞춘다.
import cv2, numpy as np
from PIL import Image
W, H = 156, 210
FACE_TOP, FACE_BOT, CX = 41, 152, 76	# 본편 장군 초상화 43장에서 같은 방법으로 잰 얼굴 상자 평균 (x 20.6 y 41.4 크기 111)
import os
_cas = cv2.CascadeClassifier(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'haarcascade_frontalface_default.xml'))	# OpenCV 4.10 휠에서 꺼낸 얼굴 찾기 파일
def find_face(im):
    g = cv2.cvtColor(np.asarray(im.convert('RGB')), cv2.COLOR_RGB2GRAY)
    s = max(g.shape) / 800; small = cv2.resize(g, (int(g.shape[1] / s), int(g.shape[0] / s))) if s > 1 else g; s = max(s, 1)
    f = _cas.detectMultiScale(small, 1.1, 5, minSize=(60, 60))
    if len(f) == 0: return None
    x, y, w, h = max(f, key=lambda r: r[2] * r[3])
    return x * s, y * s, w * s, h * s
def frame(im, w=W, h=H):
    """im: 큰 사진(보라 배경으로 바꾼 것). 표 비율에 맞춘 w x h 그림을 돌려준다. 얼굴을 못 찾으면 None."""
    f = find_face(im)
    if f is None: return None
    x, y, fw, fh = f
    k = (FACE_BOT - FACE_TOP) * h / H / fh			# 사진 -> 결과 배율
    cw, ch = w / k, h / k
    cx = x + fw / 2; left = cx - CX * w / W / k; top = y - FACE_TOP * h / H / k
    # 사진 밖으로 나가면 가장자리 색으로 채운다
    src = np.asarray(im.convert('RGB'))
    pad = int(max(cw, ch)); big = cv2.copyMakeBorder(src, pad, pad, pad, pad, cv2.BORDER_REPLICATE)
    box = (int(left + pad), int(top + pad), int(left + pad + cw), int(top + pad + ch))
    return Image.fromarray(big).crop(box).resize((w, h), Image.LANCZOS)
