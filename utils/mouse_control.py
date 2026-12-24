import pyautogui

class MouseController:
    def __init__(self):
        self.screen_width, self.screen_height = pyautogui.size()

    def move_mouse(self, x, y):
        
        safe_x = min(max(10, x), self.screen_width - 10)
        safe_y = min(max(10, y), self.screen_height - 10)
        pyautogui.moveTo(safe_x, safe_y)

    def click(self):
        pyautogui.click()

    def double_click(self):
        pyautogui.doubleClick()

    def right_click(self):
        pyautogui.rightClick()

    def right_double_click(self):
        pyautogui.click(button='right', clicks=2)

    def scroll(self, direction):
        if direction == "up":
            pyautogui.scroll(100)
        elif direction == "down":
            pyautogui.scroll(-100)
