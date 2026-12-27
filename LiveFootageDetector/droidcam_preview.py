import threading
import time


class DroidCamPreview:
    """Read the video area of the open DroidCam Client window."""
    def __init__(self):
        from windows_capture import WindowsCapture
        self.lock = threading.Lock()
        self.frame = None
        self.closed = False
        self.capture = WindowsCapture(window_name='DroidCam Client', cursor_capture=False)

        @self.capture.event
        def on_frame_arrived(frame, control):
            bgr = frame.convert_to_bgr().frame_buffer
            h, w = bgr.shape[:2]
            # Current client layout with the DroidCam Controls dock on the right.
            crop = bgr[round(h*.089):round(h*.688), round(w*.023):round(w*.772)]
            with self.lock:
                self.frame = crop.copy()

        @self.capture.event
        def on_closed():
            self.closed = True

        self.control = self.capture.start_free_threaded()

    def isOpened(self):
        return not self.closed

    def read(self):
        deadline = time.monotonic() + 3
        while not self.closed and time.monotonic() < deadline:
            with self.lock:
                if self.frame is not None:
                    return True, self.frame.copy()
            time.sleep(.03)
        return False, None

    def release(self):
        self.control.stop()
