class Game:
    def __init__(self):
        self.turn = 'x'
        self.tie = False
        self.winner = None
        self.board = {
            'a1': None, 'b1': None, 'c1': None,
            'a2': None, 'b2': None, 'c2': None,
            'a3': None, 'b3': None, 'c3': None,
        }

    def play_game(self):
        print('welcome to the game')

    def print_board(self):
        b = self.board
        print(f"""
        A   B   C
    1)  {b['a1'] or ' '} | {b['b1'] or ' '} | {b['c1'] or ' '}
        ----------
    2)  {b['a2'] or ' '} | {b['b2'] or ' '} | {b['c2'] or ' '}
        ----------
    3)  {b['a3'] or ' '} | {b['b3'] or ' '} | {b['c3'] or ' '}
        """)


    def print_message(self):
        if self.tie: 
            print("Tie game!")

        elif self.winner:  
            print(f"{self.winner} is the winner!")
       
        else:
            print(f"It's {self.turn}'s turn")

    def render(self):
        self.print_board()
        self.print_message()

    def get_move(self):
         while True:
            move = input(f"{self.turn} your move (example: A1): ").lower()
            if move in self.board:
                if self.board[move] is None:
                    self.board[move] = self.turn
                    break
                else:
                    print("That space is already taken! Try again. ಠ_ಠ ")
            else:
                print("Invalid move! Please enter a valid key (⩺_⩹)")

    
    def check_winner(self):
        winning_combinations = [
            ['a1', 'b1', 'c1'],
            ['a2', 'b2', 'c2'],
            ['a3', 'b3', 'c3'],
            ['a1', 'a2', 'a3'],
            ['b1', 'b2', 'b3'],
            ['c1', 'c2', 'c3'],
            ['a1', 'b2', 'c3'],
            ['a3', 'b2', 'c1']
        ]

        for combo in winning_combinations:
            a, b, c = combo
            if self.board[a] and self.board[a] == self.board[b] == self.board[c]:
                self.winner = self.turn
                return


game_instance = Game()
game_instance.play_game()
game_instance.print_board()
