from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label


class TicTacToeApp(App):

    def build(self):
        self.title = "Tic-Tac-Toe"
        self.current_player = "X"
        self.game_over = False

        # Main vertical container
        root = BoxLayout(orientation="vertical", padding=15, spacing=15)

        #1. Status Label
        self.status_label = Label(
            text="Player X's Turn", font_size=32, size_hint=(1, 0.15)
        )
        root.add_widget(self.status_label)

        #2. 3X3 Game Board
        board = GridLayout(cols=3, spacing=8)
        self.buttons = []

        for _ in range(9):
            btn = Button(font_size=48, bold=True)
            btn.bind(on_press=self.on_cell_press)
            self.buttons.append(btn)
            board.add_widget(btn)

        root.add_widget(board)

        #3. Reset Button
        reset_btn = Button(
            text="Restart Game",
            font_size = 24,
            size_hint=(1, 0.15),
            background_color=(0.2, 0.6, 0.8, 1)
        )
        reset_btn.bind(on_press=self.reset_game)
        root.add_widget(reset_btn)

        return root

    def on_cell_press(self, instance):
        # Ignore clicks if square is already taken or game ended
        if instance.text != "" or self.game_over:
            return

        #Mark the button

        instance.text = self.current_player
        instance.color = (
            (0.9, 0.2, 0.2, 1)
            if self.current_player == "X"
            else (0.2, 0.8, 0.4, 1)
        )

        #Check for win or tie (we will write this next)
        if self.check_winner():
            self.status_label.text = f"Player {self.current_player} Wins"
            self.game_over = True

        elif all(btn.text != "" for btn in self.buttons):
            self.status_label.text = "It's a Draw!"
            self.game_over = True
        else:
            #Swith Player
            self.current_player = "0" if self.current_player == "X" else "X"
            self.status_label.text = f"Player {self.current_player}'s Turn"

    def check_winner(self):
        win_combos = [
            (0,1,2),
            (3,4,5),
            (6,7,8),  #Rows
            (0,3,6),
            (1,4,7),
            (2,5,8), #Columns
            (0,4,8),
            (2,4,6), #Diagonals
        ]

        for a,b,c in win_combos:
            if (
                self.buttons[0].text == self.current_player
                and self.buttons[b].text == self.current_player
                and self.buttons[c].text == self.current_player
            ):
                #Highlight winning buttons
                for index in (a, b, c):
                    self.buttons[index].background_color = (0.3, 0.7, 0.3, 1)
                return True
        return False

                
    def reset_game(self, instance):
        self.current_player = "X"
        self.game_over = False
        self.status_label.text = "Player X's Turn"

        for btn in self.buttons:
            btn.text = ""
            btn.background_color = (1, 1, 1, 1)


if __name__ == "__main__":
    TicTacToeApp().run()