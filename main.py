import cv2
import pyautogui
import win32gui
import win32con
from utils.hand_detector import HandDetector
import utils.mouse_control
import time

def make_window_always_on_top(window_name):
    
    hwnd = win32gui.FindWindow(None, window_name)
    if hwnd:
        
        win32gui.SetWindowPos(
            hwnd,
            win32con.HWND_TOPMOST,
            0, 0, 0, 0,
            win32con.SWP_NOMOVE | win32con.SWP_NOSIZE
        )

def main():
    hand_detector = HandDetector()
    mouse_controller = utils.mouse_control.MouseController()

    last_left_click_time = 0
    last_right_click_time = 0
    click_delay = 1
    double_click_threshold = 0.5

    # Tentukan nama jendela
    window_name = "virtual mouse"
    cv2.namedWindow(window_name)

    screen_width, screen_height = pyautogui.size()

    while True:
        hand_landmarks, frame = hand_detector.detect_hands()

        if hand_landmarks is not None:
            smoothed_x, smoothed_y = hand_detector.get_finger_position(hand_landmarks)

            if smoothed_x is not None and smoothed_y is not None:
                x = smoothed_x
                y = smoothed_y
                mouse_controller.move_mouse(x, y)

                current_time = time.time()

                if hand_detector.is_thumb_near_index_finger(hand_landmarks):
                    if current_time - last_left_click_time > click_delay:
                        if current_time - last_left_click_time < double_click_threshold:
                            mouse_controller.double_click()
                        else:
                            mouse_controller.click()
                        last_left_click_time = current_time

                if hand_detector.is_middle_finger_near_thumb(hand_landmarks):
                    if current_time - last_right_click_time > click_delay:
                        if current_time - last_right_click_time < double_click_threshold:
                            mouse_controller.right_double_click()
                        else:
                            mouse_controller.right_click()
                        last_right_click_time = current_time

                scroll_direction = hand_detector.detect_scroll_direction(hand_landmarks)
                if scroll_direction:
                    mouse_controller.scroll(scroll_direction)

        # Tampilkan frame dengan landmarks
        cv2.imshow(window_name, frame)

        # Pastikan jendela tetap di atas
        make_window_always_on_top(window_name)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    hand_detector.cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
