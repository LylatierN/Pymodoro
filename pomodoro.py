import customtkinter as ctk
import pygame
import os
from tkinter import PhotoImage

time_set = {
    'w': 25,
    's': 5,
    'l': 30,
}

label_set = {
    'w': "Pomodoro",
    's': "Short Break",
    'l': "Long Break",
}


class Pomodoro(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window Setup
        self.title("Pydoromo")
        self.geometry("350x320")
        self.resizable(False, False)
        try:
            icon = PhotoImage(file=os.path.join(
                os.path.dirname(__file__), "icons/pymorodo.png"))
            self.iconphoto(True, icon)
        except Exception:
            pass
        self.configure(fg_color="#b44c4c")
        self._bg = "#b44c4c"
        self._btn_secondary = "#e06060"
        self._btn_secondary_hover = "#c84848"

        # Init sound
        pygame.mixer.init()
        self.sound_path = "bell.mp3"  # Place a bell.wav next to this script

        # Timer Variables
        self.time_left = 0
        self.running = False
        self.entry = 0
        self.status = "w"  # w(working) / s(short break) / l(long break)
        self.round = 1
        self.set_times()

        # --- UI Elements ---

        # Status Label (shows current phase)
        self.status_label = ctk.CTkLabel(
            self, text="", font=("Helvetica", 16), text_color="white")
        self.status_label.pack(pady=(20, 0))

        # Round Label
        self.round_label = ctk.CTkLabel(
            self, text="", font=("Helvetica", 12), text_color="white")
        self.round_label.pack(pady=(0, 0))

        # Large Time Display
        self.time_label = ctk.CTkLabel(
            self, text="00:00", font=("Helvetica", 64, "bold"), text_color="white")
        self.time_label.pack(pady=(5, 10))

        # Buttons Frame
        self.btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.btn_frame.pack(pady=20)

        # Reset Button (left)
        self.reset_btn = ctk.CTkButton(
            self.btn_frame,
            text="↺  Reset",
            width=90,
            fg_color="#e06060",
            hover_color="#c84848",
            text_color="white",
            command=self.reset_timer
        )
        self.reset_btn.pack(side="left", padx=8)

        # Toggle Button (center) — Start/Pause
        self.toggle_btn = ctk.CTkButton(
            self.btn_frame,
            text="▶  Start",
            width=100,
            fg_color="white",
            hover_color="#f0f0f0",
            text_color="#b44c4c",
            command=self.toggle_timer
        )
        self.toggle_btn.pack(side="left", padx=8)

        # End Phase Button (right)
        self.end_btn = ctk.CTkButton(
            self.btn_frame,
            text="Skip  ⏭",
            width=90,
            fg_color="#e06060",
            hover_color="#c84848",
            text_color="white",
            command=self.end_phase
        )
        self.end_btn.pack(side="left", padx=8)

        self.update_label()
        self.update_status_label()
        self._timer_id = None

    # --- Logic Methods ---

    def toggle_timer(self):
        """Toggles between starting and pausing the timer."""
        if not self.running:
            if self.time_left == 0:
                self.set_times()

            if self.time_left > 0:
                self.running = True
                self.toggle_btn.configure(
                    text="⏸  Pause",
                    fg_color="white",
                    hover_color="#f0f0f0",
                    text_color=self._bg
                )
                self.update_timer()
        else:
            self.running = False
            self.toggle_btn.configure(
                text="▶  Start",
                fg_color="white",
                hover_color="#f0f0f0",
                text_color=self._bg
            )

    def play_sound(self):
        """Play notification sound if the file exists."""
        if os.path.exists(self.sound_path):
            try:
                sound = pygame.mixer.Sound(self.sound_path)
                sound.play()
            except Exception as e:
                print(f"Could not play sound: {e}")
        else:
            print(f"Sound file not found: {self.sound_path}")

    def set_times(self):
        self.entry = time_set[self.status]
        self.time_left = time_set[self.status] * 60

    def update_colors(self):
        """Update window and button colors based on current status."""
        if self.status == 'w':
            self._bg = "#b44c4c"
            self._btn_secondary = "#e06060"
            self._btn_secondary_hover = "#c84848"
        else:
            self._bg = "#5fa484"
            self._btn_secondary = "#7dd4a4"
            self._btn_secondary_hover = "#5fb888"
        self.configure(fg_color=self._bg)
        self.toggle_btn.configure(text_color=self._bg)
        self.reset_btn.configure(
            fg_color=self._btn_secondary, hover_color=self._btn_secondary_hover)
        self.end_btn.configure(fg_color=self._btn_secondary,
                               hover_color=self._btn_secondary_hover)

    def advance_status(self):
        """Move to next status and update round count."""
        if self.status == 'w':
            if self.round % 3 == 0:
                self.status = 'l'
                self.round += 1
            else:
                self.status = 's'
                self.round += 1
        else:
            self.status = 'w'

        self.set_times()
        self.update_colors()
        self.update_label()
        self.update_status_label()

    def end_phase(self):
        """Skip the current phase and advance to the next one."""
        self.running = False
        if self._timer_id:
            self.after_cancel(self._timer_id)
            self._timer_id = None
        pygame.mixer.stop()
        self.advance_status()
        self.update_colors()
        self.toggle_btn.configure(
            text="▶  Start",
            fg_color="white",
            hover_color="#f0f0f0",
            text_color=self._bg
        )

    def reset_timer(self):
        """Stops the timer and resets the current phase (does not advance)."""
        self.running = False
        if self._timer_id:
            self.after_cancel(self._timer_id)
            self._timer_id = None
        pygame.mixer.stop()
        self.set_times()
        self.toggle_btn.configure(
            text="▶  Start",
            fg_color=self._btn_primary,
            hover_color=self._btn_primary_hover
        )
        self.update_label()

    def update_timer(self):
        """The recursive loop that handles the countdown."""
        if self.running and self.time_left > 0:
            self.time_left -= 1
            self.update_label()
            self._timer_id = self.after(1000, self.update_timer)
        elif self.time_left == 0:
            self.running = False
            if self.status == 'w':
                self.play_sound()
            self.advance_status()
            self.toggle_btn.configure(
                text="▶  Start",
                fg_color="white",
                hover_color="#f0f0f0",
                text_color=self._bg
            )

    def update_label(self):
        """Formats the remaining seconds into MM:SS and updates the label."""
        mins, secs = divmod(self.time_left, 60)
        self.time_label.configure(text=f"{mins:02d}:{secs:02d}")

    def update_status_label(self):
        """Updates the status and round labels to reflect current phase."""
        self.status_label.configure(text=label_set[self.status])
        if self.status == 'w':
            self.round_label.configure(text=f"Round {self.round}")
        else:
            self.round_label.configure(text="")


if __name__ == "__main__":
    ctk.set_appearance_mode("System")
    ctk.set_default_color_theme("blue")

    app = Pomodoro()
    app.mainloop()
