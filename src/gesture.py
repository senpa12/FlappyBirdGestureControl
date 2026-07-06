import cv2
import mediapipe as mp


class GestureControl:

    def __init__(self):

        # Kamera
        self.cap = cv2.VideoCapture(
            0,
            cv2.CAP_DSHOW
        )

        print(
            "Camera opened:",
            self.cap.isOpened()
        )

        # MediaPipe Hands
        self.mp_hands = mp.solutions.hands

        self.hands = self.mp_hands.Hands(
            max_num_hands=1,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )

        self.mp_draw = mp.solutions.drawing_utils

        # Cooldown Gesture Flap
        self.finger_was_up = False

    # =========================
    # FLAP GESTURE
    # =========================
    def get_flap(self):

        success, frame = self.cap.read()

        if not success:
            return False

        frame = cv2.flip(frame, 1)

        rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        result = self.hands.process(rgb)

        flap = False

        if result.multi_hand_landmarks:

            for hand in result.multi_hand_landmarks:

                self.mp_draw.draw_landmarks(
                    frame,
                    hand,
                    self.mp_hands.HAND_CONNECTIONS
                )

                # Telunjuk
                index_tip = hand.landmark[8]
                index_pip = hand.landmark[6]

                # Jari Tengah
                middle_tip = hand.landmark[12]
                middle_pip = hand.landmark[10]

                # Jari Manis
                ring_tip = hand.landmark[16]
                ring_pip = hand.landmark[14]

                # Kelingking
                pinky_tip = hand.landmark[20]
                pinky_pip = hand.landmark[18]    
                
                index_up = index_tip.y < index_pip.y
                middle_up = middle_tip.y < middle_pip.y
                ring_up = ring_tip.y < ring_pip.y
                pinky_up = pinky_tip.y < pinky_pip.y

                finger_up = (
                index_up
                and not middle_up
                and not ring_up
                and not pinky_up
                )

                # Flap hanya saat transisi
                if (
                    finger_up
                    and not self.finger_was_up
                ):
                    flap = True

                self.finger_was_up = finger_up

        cv2.imshow(
            "Gesture Control",
            frame
        )

        cv2.waitKey(1)

        return flap

    # =========================
    # RESTART GESTURE
    # =========================
    def get_restart(self):

        success, frame = self.cap.read()

        if not success:
            return False

        frame = cv2.flip(frame, 1)

        rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        result = self.hands.process(rgb)

        restart = False

        if result.multi_hand_landmarks:

            for hand in result.multi_hand_landmarks:

                # Telunjuk
                index_up = (
                    hand.landmark[8].y
                    < hand.landmark[6].y
                )

                # Tengah
                middle_up = (
                    hand.landmark[12].y
                    < hand.landmark[10].y
                )

                # Manis
                ring_up = (
                    hand.landmark[16].y
                    < hand.landmark[14].y
                )

                # Kelingking
                pinky_up = (
                    hand.landmark[20].y
                    < hand.landmark[18].y
                )

                fingers_up = sum([
                    index_up,
                    middle_up,
                    ring_up,
                    pinky_up
                ])

                if fingers_up >= 4:
                    restart = True

        return restart

    # =========================
    # CLOSE CAMERA
    # =========================
    def release(self):

        self.cap.release()
        cv2.destroyAllWindows()
        