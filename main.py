import random

class Tile:
    def __init__(self, value=0):
        self.value = value

    def to_string(self):
        return str(self.value)

class Board:
    def __init__(self, size=4):
        self.size = size
        self.tiles = [[Tile() for _ in range(size)] for _ in range(size)]

    def to_string(self):
        lines = []
        for i in range(self.size):
            line = "|".join(str(self.tiles[i][j].to_string()) for j in range(self.size))
            lines.append(line)
        return "\n".join(lines)

    def get_empty_tiles(self):
        empty_tiles = []
        for i in range(self.size):
            for j in range(self.size):
                if self.tiles[i][j].value == 0:
                    empty_tiles.append((i, j))
        return empty_tiles

    def add_random_tile(self):
        empty_tiles = self.get_empty_tiles()
        if empty_tiles:
            x, y = random.choice(empty_tiles)
            r = random.random()
            tile_value = 2 if r < 0.9 else 4
            self.tiles[x][y] = Tile(tile_value)

class Game:
    def __init__(self, size=4):
        self.board = Board(size)
        self.score = 0
        self.is_over = False

    def move_left(self):
        self.is_over = True
        for i in range(self.board.size):
            tiles = [tile for tile in self.board.tiles[i] if tile.value != 0]
            flag = False
            for j in range(len(tiles) - 1):
                if tiles[j].value == tiles[j + 1].value and not flag:
                    tiles[j].value *= 2
                    self.score += tiles[j].value
                    tiles[j+1].value = 0
                    flag = True
                    self.is_over = False
            self.board.tiles[i] = [Tile(0) for _ in range(self.board.size)]
            for j, tile in enumerate(tiles):
                self.board.tiles[i][j] = tile

    def move_right(self):
        self.rotate_board(180)
        self.move_left()
        self.rotate_board(180)

    def move_up(self):
        self.rotate_board(-90)
        self.move_left()
        self.rotate_board(90)

    def move_down(self):
        self.rotate_board(90)
        self.move_left()
        self.rotate_board(-90)

    def rotate_board(self, corner):
        if corner == 90:
            self.board.tiles = [[self.board.tiles[self.board.size - j - 1][i] for j in range(self.board.size)] for i in range(self.board.size)]
        elif corner == -90:
            self.board.tiles = [[self.board.tiles[j][self.board.size - i - 1] for j in range(self.board.size)] for i in range(self.board.size)]
        elif corner == 180:
            self.board.tiles = [[self.board.tiles[self.board.size-i-1][self.board.size - j - 1] for j in range(self.board.size)] for i in range(self.board.size)]

    def is_game_over(self):
        if not self.is_over:
            return False
        for i in range(self.board.size):
            for j in range(self.board.size):
                if self.board.tiles[i][j].value == 0:
                    return False
                if i > 0 and self.board.tiles[i][j].value == self.board.tiles[i - 1][j].value:
                    return False
                if i < self.board.size - 1 and self.board.tiles[i][j].value == self.board.tiles[i + 1][j].value:
                    return False
                if j > 0 and self.board.tiles[i][j].value == self.board.tiles[i][j - 1].value:
                    return False
                if j < self.board.size - 1 and self.board.tiles[i][j].value == self.board.tiles[i][j + 1].value:
                    return False
        return True

game = Game()
while not game.is_game_over():
    print("Счёт:", game.score)
    print(game.board.to_string())
    direction = input("Ваш ход(вверх, вниз, вправо, влево): ")
    if direction == "влево":
        game.move_left()
    elif direction == "вправо":
        game.move_right()
    elif direction == "вверх":
        game.move_up()
    elif direction == "вниз":
        game.move_down()
    game.board.add_random_tile()
print("---ИГРА ОКОНЧЕНА! ПОЗДРАВЛЯЮ С ПОБЕДОЙ!---")
print("Счёт:", game.score)
