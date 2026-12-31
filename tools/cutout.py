# -*- coding: utf-8 -*-
"""Cut the two anime portraits out of their cream backgrounds (GrabCut + feather)
and export trimmed WebP with alpha into assets/."""
import sys, os
import numpy as np
import cv2

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "assets")


def cutout(name, rect, fg_rect, crop_bottom=None, iters=6, erode=2, extra_bg=(), extra_fg=(), clear_rects=()):
    img = cv2.imread(os.path.join(A, name + ".jpg"))
    h, w = img.shape[:2]
    x0, y0, x1, y1 = rect
    mask = np.full((h, w), cv2.GC_BGD, np.uint8)
    mask[y0:y1, x0:x1] = cv2.GC_PR_BGD
    fx0, fy0, fx1, fy1 = fg_rect
    mask[fy0:fy1, fx0:fx1] = cv2.GC_PR_FGD
    # confident foreground core
    cx0 = (fx0 + fx1) // 2 - (fx1 - fx0) // 5
    cx1 = (fx0 + fx1) // 2 + (fx1 - fx0) // 5
    cy0 = (fy0 + fy1) // 2 - (fy1 - fy0) // 4
    cy1 = (fy0 + fy1) // 2 + (fy1 - fy0) // 4
    mask[cy0:cy1, cx0:cx1] = cv2.GC_FGD
    # explicit seeds win over the automatic core
    for (a, b, c, d) in extra_bg:
        mask[b:d, a:c] = cv2.GC_BGD
    for (a, b, c, d) in extra_fg:
        mask[b:d, a:c] = cv2.GC_FGD
    bgd = np.zeros((1, 65), np.float64)
    fgd = np.zeros((1, 65), np.float64)
    cv2.grabCut(img, mask, None, bgd, fgd, iters, cv2.GC_INIT_WITH_MASK)
    alpha = np.where((mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
    for (a, b, c, d) in clear_rects:
        alpha[b:d, a:c] = 0
    if erode:
        k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (erode * 2 + 1, erode * 2 + 1))
        alpha = cv2.erode(alpha, k, iterations=1)
    # remove small foreground specks, keep largest component
    n, lab, stats, _ = cv2.connectedComponentsWithStats(alpha, 8)
    if n > 1:
        best = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
        alpha = np.where(lab == best, 255, 0).astype(np.uint8)
    # fill holes inside the silhouette
    inv = cv2.bitwise_not(alpha)
    n2, lab2, stats2, _ = cv2.connectedComponentsWithStats(inv, 4)
    for i in range(1, n2):
        x, y, ww, hh, area = stats2[i]
        if x > 0 and y > 0 and x + ww < w and y + hh < h and area < w * h * 0.02:
            alpha[lab2 == i] = 255
    alpha = cv2.GaussianBlur(alpha, (5, 5), 0)
    rgba = cv2.cvtColor(img, cv2.COLOR_BGR2RGBA)
    rgba[:, :, 3] = alpha
    out = cv2.cvtColor(rgba, cv2.COLOR_RGBA2BGRA)
    ys, xs = np.where(alpha > 8)
    by0, by1 = ys.min(), ys.max() + 1
    bx0, bx1 = xs.min(), xs.max() + 1
    if crop_bottom is not None:
        by1 = min(by1, crop_bottom)
    cut = out[by0:by1, bx0:bx1]
    # resize to target height (2x display, max 760)
    target_h = 760
    sc = target_h / cut.shape[0]
    cut = cv2.resize(cut, (int(cut.shape[1] * sc), target_h), interpolation=cv2.INTER_AREA)
    cv2.imwrite(os.path.join(A, "cut_" + name + ".png"), cut)
    # preview on dark bg
    prev = np.zeros((target_h, cut.shape[1], 3), np.float64)
    bg = np.array([46, 16, 20], np.float64)  # BGR deep plum
    a = (cut[:, :, 3:4].astype(np.float64)) / 255.0
    prev = cut[:, :, :3].astype(np.float64) * a + bg * (1 - a)
    cv2.imwrite(os.path.join(ROOT, "shots", "cutprev_" + name + ".png"), prev.astype(np.uint8))
    print(name, "bbox", (bx0, by0, bx1, by1), "->", cut.shape)


if __name__ == "__main__":
    which = sys.argv[1:] or ["him", "her"]
    if "him" in which:
        # boy: 1280x1706
        cutout("him", rect=(240, 90, 1210, 1706), fg_rect=(330, 150, 1150, 1706),
               extra_bg=[(840, 300, 1000, 548)], clear_rects=[(829, 544, 908, 581)])
    if "her" in which:
        # girl: 1088x2400, bust only (crop y<=1780)
        cutout("her", rect=(160, 500, 1020, 1560), fg_rect=(200, 530, 990, 1555), crop_bottom=1560,
               extra_bg=[(195, 300, 350, 790), (825, 300, 940, 700)],
               extra_fg=[(430, 800, 730, 1180), (450, 570, 680, 820), (420, 1320, 740, 1550)])
