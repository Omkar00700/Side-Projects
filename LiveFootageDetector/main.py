import argparse
from pathlib import Path

import cv2
import numpy as np
import torch
from ultralytics import YOLO


def landscape(frame):
    h, w = frame.shape[:2]
    scale = min(960 / w, 540 / h)
    nw, nh = max(1, round(w * scale)), max(1, round(h * scale))
    canvas = np.zeros((540, 960, 3), dtype=np.uint8)
    x, y = (960-nw)//2, (540-nh)//2
    canvas[y:y+nh, x:x+nw] = cv2.resize(frame, (nw, nh))
    return canvas


def main():
    parser = argparse.ArgumentParser(description='Live person detection')
    parser.add_argument('--source', help='Camera index or video URL. Default is DroidCam preview.')
    parser.add_argument('--rotate', type=int, choices=[0, 90, 180, 270], default=90)
    parser.add_argument('--confidence', type=float, default=0.65)
    args = parser.parse_args()
    if args.source is None:
        from droidcam_preview import DroidCamPreview
        camera = DroidCamPreview()
    else:
        source = int(args.source) if args.source.isdecimal() else args.source
        camera = cv2.VideoCapture(source)
    if not camera.isOpened():
        camera.release()
        raise SystemExit('Open DroidCam Client and connect your phone first.')
    try:
        torch.set_num_threads(2)
        model = YOLO(str(Path(__file__).with_name('yolo11n-pose.pt')))
        rotation = {90: cv2.ROTATE_90_CLOCKWISE, 180: cv2.ROTATE_180,
                    270: cv2.ROTATE_90_COUNTERCLOCKWISE}
        while True:
            ok, frame = camera.read()
            if not ok:
                print('Camera disconnected.')
                break
            if args.rotate:
                frame = cv2.rotate(frame, rotation[args.rotate])
            result = model.predict(frame, classes=[0], conf=args.confidence,
                                   imgsz=640, device='cpu', verbose=False)[0]
            count = 0
            if result.boxes is not None and result.keypoints is not None:
                boxes = result.boxes.xyxy.cpu().numpy()
                points = result.keypoints.conf.cpu().numpy()
                for box, kp in zip(boxes, points):
                    if (kp >= .35).sum() < 5 or (kp[5:13] >= .35).sum() < 2:
                        continue
                    x1, y1, x2, y2 = map(int, box)
                    cv2.rectangle(frame, (x1,y1), (x2,y2), (0,220,80), 2)
                    cv2.putText(frame, 'Person', (x1,max(22,y1-8)),
                                cv2.FONT_HERSHEY_SIMPLEX, .7, (0,220,80), 2)
                    count += 1
            view = landscape(frame)
            cv2.putText(view, f'People detected: {count}', (12,28),
                        cv2.FONT_HERSHEY_SIMPLEX, .7, (255,255,255), 2)
            cv2.imshow('Live Footage Detector - R rotate, Q quit', view)
            key = cv2.waitKey(1) & 0xff
            if key == ord('q'):
                break
            if key == ord('r'):
                args.rotate = (args.rotate + 90) % 360
    finally:
        camera.release()
        cv2.destroyAllWindows()


if __name__ == '__main__':
    main()
