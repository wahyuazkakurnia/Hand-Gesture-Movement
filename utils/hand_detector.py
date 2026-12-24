import cv2
import pyautogui
import mediapipe as mp
from utils.smoothing import moving_average

class HandDetector:
    def __init__(self):
        self.cap = cv2.VideoCapture(0)
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(max_num_hands=1)
        self.mp_drawing = mp.solutions.drawing_utils
        self.x_values = []
        self.y_values = []
        self.screen_width, self.screen_height = pyautogui.size()  # Get the screen size

    def detect_hands(self):
        success, frame = self.cap.read()
        if not success:
            return None, frame

        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(frame_rgb)

        if results.multi_hand_landmarks:
            hand_landmarks = results.multi_hand_landmarks[0]
            self.mp_drawing.draw_landmarks(frame, hand_landmarks, self.mp_hands.HAND_CONNECTIONS)
            return hand_landmarks, frame
        return None, frame

    def get_finger_position(self, hand_landmarks):
        index_finger = hand_landmarks.landmark[self.mp_hands.HandLandmark.INDEX_FINGER_TIP]

        smoothed_x = moving_average(self.x_values, index_finger.x)
        smoothed_y = moving_average(self.y_values, index_finger.y)

        inverted_x = self.screen_width - (smoothed_x * self.screen_width)
        screen_y = smoothed_y * self.screen_height

        return inverted_x, screen_y

    def are_index_and_middle_fingers_up(self, hand_landmarks):
        index_finger_tip = hand_landmarks.landmark[self.mp_hands.HandLandmark.INDEX_FINGER_TIP]
        middle_finger_tip = hand_landmarks.landmark[self.mp_hands.HandLandmark.MIDDLE_FINGER_TIP]
        ring_finger_tip = hand_landmarks.landmark[self.mp_hands.HandLandmark.RING_FINGER_TIP]
        pinky_finger_tip = hand_landmarks.landmark[self.mp_hands.HandLandmark.PINKY_TIP]

        # Correct Mediapipe attribute names for finger joints (PIP: Proximal Interphalangeal Joints)
        is_index_up = index_finger_tip.y < hand_landmarks.landmark[self.mp_hands.HandLandmark.INDEX_FINGER_PIP].y
        is_middle_up = middle_finger_tip.y < hand_landmarks.landmark[self.mp_hands.HandLandmark.MIDDLE_FINGER_PIP].y
        is_ring_down = ring_finger_tip.y > hand_landmarks.landmark[self.mp_hands.HandLandmark.RING_FINGER_PIP].y
        is_pinky_down = pinky_finger_tip.y > hand_landmarks.landmark[self.mp_hands.HandLandmark.PINKY_PIP].y

        # Return True only if index and middle are up, and ring and pinky are down
        return is_index_up and is_middle_up and is_ring_down and is_pinky_down


    def detect_scroll_direction(self, hand_landmarks):
        if self.are_index_and_middle_fingers_up(hand_landmarks):
            index_finger = hand_landmarks.landmark[self.mp_hands.HandLandmark.INDEX_FINGER_TIP]
            middle_finger = hand_landmarks.landmark[self.mp_hands.HandLandmark.MIDDLE_FINGER_TIP]

            # Check for scrolling up or down based on finger positions
            if index_finger.y < middle_finger.y:
                return "up"
            elif index_finger.y > middle_finger.y:
                return "down"
        return None

    def is_thumb_near_index_finger(self, hand_landmarks):
        thumb_tip = hand_landmarks.landmark[self.mp_hands.HandLandmark.THUMB_TIP]
        index_tip = hand_landmarks.landmark[self.mp_hands.HandLandmark.INDEX_FINGER_TIP]
        return self.calculate_distance(thumb_tip, index_tip) < 0.05

    def is_middle_finger_near_thumb(self, hand_landmarks):
        thumb_tip = hand_landmarks.landmark[self.mp_hands.HandLandmark.THUMB_TIP]
        middle_tip = hand_landmarks.landmark[self.mp_hands.HandLandmark.MIDDLE_FINGER_TIP]
        return self.calculate_distance(thumb_tip, middle_tip) < 0.05


    @staticmethod
    def calculate_distance(point1, point2):
        return ((point1.x - point2.x) ** 2 + (point1.y - point2.y) ** 2) ** 0.5
