class rubix_cube:
    def __init__(self):
        self.whi = [['x'] * 3 for _ in range(3)]  # Top
        self.yel = [['x'] * 3 for _ in range(3)]  # Bottom
        self.red = [['x'] * 3 for _ in range(3)]  # Left
        self.ora = [['x'] * 3 for _ in range(3)]  # Right
        self.blu = [['x'] * 3 for _ in range(3)]  # Front
        self.gre = [['x'] * 3 for _ in range(3)]  # Back

    def cube_printer(self):
        color_map = {
            '1': '⬜️',  # White
            '2': '🔵',  # Blue
            '3': '🟧',  # Orange
            '4': '🟡',  # Yellow
            '5': '🟩',  # Green
            '6': '🔴',  # Red
            'x': '⬛'   # Placeholder/default
        }

        def map_face(face):
            return [[color_map.get(cell, '⬛') for cell in row] for row in face]

        whi = map_face(self.whi)
        blu = map_face(self.blu)
        ora = map_face(self.ora)
        yel = map_face(self.yel)
        gre = map_face(self.gre)
        red = map_face(self.red)

        def print_face(face):
            for row in face:
                print(' '.join(row))

        print("\nCurrent Rubik's Cube State:\n")
        # Print top face
        for row in whi:
            print("      " + ' '.join(row))
        # Print middle row: red, blue, ora, green
        for r, b, o, g in zip(red, blu, ora, gre):
            print(' '.join(r) + '   ' + ' '.join(b) + '   ' + ' '.join(o) + '   ' + ' '.join(g))
        # Print bottom face
        for row in yel:
            print("      " + ' '.join(row))
        print()


    def set_faces(self, face_name):
        display_names = {
            "whi": "Top",
            "blu": "Front",
            "ora": "Right",
            "yel": "Bottom",
            "gre": "Back",
            "red": "Left"
        }
        print(f"Enter the colours on the {display_names[face_name]} face.")
        face = []
        for i in range(3):
            face.append(input(f"Enter row {i+1}: ").split())
        setattr(self, face_name, face)

    def top_clockwise(self, face):
        return [list(row) for row in zip(*face[::-1])]

    def top_anticlockwise(self, face):
        return [list(row) for row in zip(*face)][::-1]

    def rig_clockwise(self):
        self.ora = self.top_clockwise(self.ora)
        top = [self.whi[i][2] for i in range(3)]
        front = [self.blu[i][2] for i in range(3)]
        bottom = [self.yel[i][2] for i in range(3)]
        back = [self.gre[2 - i][0] for i in range(3)]
        for i in range(3):
            self.whi[i][2] = front[i]
            self.blu[i][2] = bottom[i]
            self.yel[i][2] = back[i]
            self.gre[2 - i][0] = top[i]

    def rig_anticlockwise(self):
        self.ora = self.top_anticlockwise(self.ora)
        top = [self.whi[i][2] for i in range(3)]
        front = [self.blu[i][2] for i in range(3)]
        bottom = [self.yel[i][2] for i in range(3)]
        back = [self.gre[2 - i][0] for i in range(3)]
        for i in range(3):
            self.whi[i][2] = back[i]
            self.blu[i][2] = top[i]
            self.yel[i][2] = front[i]
            self.gre[2 - i][0] = bottom[i]

    def lef_clockwise(self):
        self.red = self.top_clockwise(self.red)
        top = [self.whi[i][0] for i in range(3)]
        front = [self.blu[i][0] for i in range(3)]
        bottom = [self.yel[i][0] for i in range(3)]
        back = [self.gre[2 - i][2] for i in range(3)]
        for i in range(3):
            self.whi[i][0] = back[i]
            self.blu[i][0] = top[i]
            self.yel[i][0] = front[i]
            self.gre[2 - i][2] = bottom[i]

    def lef_anticlockwise(self):
        self.red = self.top_anticlockwise(self.red)
        top = [self.whi[i][0] for i in range(3)]
        front = [self.blu[i][0] for i in range(3)]
        bottom = [self.yel[i][0] for i in range(3)]
        back = [self.gre[2 - i][2] for i in range(3)]
        for i in range(3):
            self.whi[i][0] = front[i]
            self.blu[i][0] = bottom[i]
            self.yel[i][0] = back[i]
            self.gre[2 - i][2] = top[i]

    def fro_clockwise(self):
        self.blu = self.top_clockwise(self.blu)
        top = self.whi[2][:]
        right = [self.ora[i][0] for i in range(3)]
        bottom = self.yel[0][:]
        left = [self.red[i][2] for i in range(3)]
        self.whi[2] = left[::-1]
        for i in range(3):
            self.ora[i][0] = top[i]
        self.yel[0] = right[::-1]
        for i in range(3):
            self.red[i][2] = bottom[i]

    def fro_anticlockwise(self):
        self.blu = self.top_anticlockwise(self.blu)
        top = self.whi[2][:]
        right = [self.ora[i][0] for i in range(3)]
        bottom = self.yel[0][:]
        left = [self.red[i][2] for i in range(3)]
        self.whi[2] = right[:]
        for i in range(3):
            self.ora[i][0] = bottom[::-1][i]
        self.yel[0] = left[:][::-1]
        for i in range(3):
            self.red[i][2] = top[i]

    def bac_clockwise(self):
        self.gre = self.top_clockwise(self.gre)
        top = self.whi[0][:]
        left = [self.red[i][0] for i in range(3)]
        bottom = self.yel[2][:]
        right = [self.ora[i][2] for i in range(3)]
        self.whi[0] = right[::-1]
        for i in range(3):
            self.red[i][0] = top[i]
        self.yel[2] = left[::-1]
        for i in range(3):
            self.ora[i][2] = bottom[i]

    def bac_anticlockwise(self):
        self.gre = self.top_anticlockwise(self.gre)
        top = self.whi[0][:]
        left = [self.red[i][0] for i in range(3)]
        bottom = self.yel[2][:]
        right = [self.ora[i][2] for i in range(3)]
        self.whi[0] = left[:]
        for i in range(3):
            self.red[i][0] = bottom[::-1][i]
        self.yel[2] = right[:][::-1]
        for i in range(3):
            self.ora[i][2] = top[i]

    def mid_up(self):  # rotates the middle row (row 1) left (like a horizontal slice turn)
        temp = self.red[1][:]
        self.red[1] = self.blu[1][:]
        self.blu[1] = self.ora[1][:]
        self.ora[1] = self.gre[1][:]
        self.gre[1] = temp

    def mid_down(self):  # reverse of mid_up
        temp = self.red[1][:]
        self.red[1] = self.gre[1][:]
        self.gre[1] = self.ora[1][:]
        self.ora[1] = self.blu[1][:]
        self.blu[1] = temp

    def mid_left(self):  # rotates the middle vertical column forward
        temp = [self.whi[i][1] for i in range(3)]
        for i in range(3):
            self.whi[i][1] = self.gre[2 - i][1]
            self.gre[2 - i][1] = self.yel[i][1]
            self.yel[i][1] = self.blu[i][1]
            self.blu[i][1] = temp[i]

    def mid_right(self):  # reverse of mid_left
        temp = [self.whi[i][1] for i in range(3)]
        for i in range(3):
            self.whi[i][1] = self.blu[i][1]
            self.blu[i][1] = self.yel[i][1]
            self.yel[i][1] = self.gre[2 - i][1]
            self.gre[2 - i][1] = temp[i]
