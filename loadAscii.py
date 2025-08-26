import os
import time
import math
import random
import argparse
from itertools import cycle

# === Load ASCII art from file ===
def load_ascii_art(filepath="asciiArt.txt"):
    arts = {}
    current_name = None
    current_lines = []
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line.strip():
                continue
            # section headers are simple words, not lines of art
            if line.strip().lower() in ["berserk logo", "monas", "onkar"]:
                if current_name and current_lines:
                    arts[current_name.lower()] = current_lines
                current_name = line.strip().lower()
                current_lines = []
            else:
                current_lines.append(line)
        if current_name and current_lines:
            arts[current_name.lower()] = current_lines
    return arts

ASCII_ARTS = load_ascii_art()

# Clear screen
def clear():
    os.system('clear' if os.name == 'posix' else 'cls')

# === Shared reveal/dissolve function ===
def animate_ascii_reveal(name, hold=2.0):
    if name not in ASCII_ARTS:
        print(f"❌ ASCII art '{name}' not found in asciiArt.txt")
        return

    target = ASCII_ARTS[name]
    h, w = len(target), max(len(row) for row in target)
    chaos_chars = list("░▒▓█▄▀▐▌▆▇▉▊▋●◉✦✧*+#@")
    grid = [[random.choice(chaos_chars) for _ in range(w)] for _ in range(h)]

    def display():
        print("\n".join("".join(row) for row in grid))

    positions = [(r, c) for r in range(h) for c in range(len(target[r]))]
    random.shuffle(positions)

    # Initial chaos
    clear()
    display()
    time.sleep(1)

    # Reveal
    for idx in range(0, len(positions), 5):
        clear()
        for r, c in positions[idx:idx+5]:
            grid[r][c] = target[r][c]
        display()
        time.sleep(0.05)

    time.sleep(hold)

    # Dissolve back to chaos
    random.shuffle(positions)
    for idx in range(0, len(positions), 5):
        clear()
        for r, c in positions[idx:idx+5]:
            grid[r][c] = random.choice(chaos_chars)
        display()
        time.sleep(0.04)

    time.sleep(0.5)

# === Existing animations (unchanged except removed hardcoded ascii logos) ===
def animate_orbit():
    width, height = 20, 10
    for i in range(40):
        clear()
        grid = [[' ' for _ in range(width)] for _ in range(height)]
        angle = i * 0.3
        x = int(width // 2 + 7 * math.cos(angle))
        y = int(height // 2 + 4 * math.sin(angle))
        x = max(0, min(width - 1, x))
        y = max(0, min(height - 1, y))
        grid[y][x] = '◉'
        grid[height//2][width//2] = '★'
        print('\n'.join(''.join(row) for row in grid))
        time.sleep(0.2)

def animate_binary_stars():
    width, height = 25, 12
    for i in range(40):
        clear()
        grid = [[' ' for _ in range(width)] for _ in range(height)]
        angle = i * 0.2
        radius = 6
        x1 = int(width//2 + radius * math.cos(angle))
        y1 = int(height//2 + radius * math.sin(angle))
        x2 = int(width//2 + radius * math.cos(angle + math.pi))
        y2 = int(height//2 + radius * math.sin(angle + math.pi))
        if 0 <= y1 < height and 0 <= x1 < width:
            grid[y1][x1] = '⊛'
        if 0 <= y2 < height and 0 <= x2 < width:
            grid[y2][x2] = '⊗'
        grid[height//2][width//2] = '●'
        print('\n'.join(''.join(row) for row in grid))
        time.sleep(0.15)

def animate_monas_formation():
    animate_ascii_reveal("monas")

def animate_devil_from_lava():
    width, height = 40, 12
    lava_wave = [3, 5, 4, 6, 5, 7, 6, 5, 4, 5, 6, 5, 4, 3, 4, 5, 6, 7, 6, 5]

    devil = [
        "  ▄████▄  ",
        " ██▀  ▀██ ",
        " ██    ██ ",
        "  ▀█▄▄█▀  ",
        "   ▄██▄   ",
        "  ▄▀  ▀▄  ",
        " █  ▄▄  █ ",
        " █ ████ █ ",
        "  █    █  ",
        "  ▀▀▀▀▀▀  "
    ]

    devil_h, devil_w = len(devil), len(devil[0])
    center_x = width // 2 - devil_w // 2

    for frame in range(25):
        clear()
        grid = [[' ' for _ in range(width)] for _ in range(height)]

        # Draw lava
        for x in range(width):
            wave_height = int(10 - (lava_wave[x % len(lava_wave)] + math.sin(frame * 0.3 + x * 0.2) * 1.5))
            wave_height = max(0, min(height - 1, wave_height))
            for y in range(wave_height, height):
                if y < height:
                    grid[y][x] = random.choice(['█', '▓', '▒', '░', '*'])

        # Devil rising
        devil_y_start = height + 10 - frame * 2
        if devil_y_start < height:
            for dr in range(devil_h):
                gr = devil_y_start + dr
                if 0 <= gr < height:
                    for dc in range(devil_w):
                        if 0 <= center_x + dc < width:
                            ch = devil[dr][dc]
                            if ch != ' ':
                                grid[gr][center_x + dc] = ch

        # Embers
        for _ in range(5):
            x = random.randint(0, width - 1)
            y = random.randint(0, height // 2)
            if 0 <= y < height:
                grid[y][x] = random.choice(['*', '+', '✦'])

        print('\n'.join(''.join(row) for row in grid))
        time.sleep(0.15)

def animate_matrix_rain():
    width, height = 50, 15
    chars = "アイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤユヨラリルレロワヲン0123456789"
    columns = []
    for x in range(width):
        columns.append({
            'y': random.randint(-height, 0),
            'speed': random.choice([1, 2, 3]),
            'chars': [random.choice(chars) for _ in range(random.randint(5, 15))]
        })
    for frame in range(100):
        clear()
        grid = [[' ' for _ in range(width)] for _ in range(height)]
        for x, col in enumerate(columns):
            for i, char in enumerate(col['chars']):
                y = col['y'] + i
                if 0 <= y < height:
                    grid[y][x] = char
            col['y'] += col['speed']
            if col['y'] > height + len(col['chars']):
                col['y'] = random.randint(-height, -5)
                col['speed'] = random.choice([1, 2, 3])
                col['chars'] = [random.choice(chars) for _ in range(random.randint(5, 15))]
        print('\n'.join(''.join(row) for row in grid))
        time.sleep(0.1)

def animate_bouncing_ball():
    width, height = 30, 12
    x, y = width // 2, height // 2
    dx, dy = 1, 1
    for frame in range(60):
        clear()
        grid = [[' ' for _ in range(width)] for _ in range(height)]
        for i in range(width):
            grid[0][i] = '─'
            grid[height-1][i] = '─'
        for i in range(height):
            grid[i][0] = '│'
            grid[i][width-1] = '│'
        grid[0][0] = '┌'
        grid[0][width-1] = '┐'
        grid[height-1][0] = '└'
        grid[height-1][width-1] = '┘'
        x += dx
        y += dy
        if x <= 1 or x >= width - 2:
            dx = -dx
        if y <= 1 or y >= height - 2:
            dy = -dy
        x = max(1, min(width - 2, x))
        y = max(1, min(height - 2, y))
        grid[y][x] = '●'
        print('\n'.join(''.join(row) for row in grid))
        time.sleep(0.1)

def animate_berserk_formation():
    animate_ascii_reveal("berserk logo")

def animate_wave():
    width, height = 60, 15
    for frame in range(60):
        clear()
        grid = [[' ' for _ in range(width)] for _ in range(height)]
        for x in range(width):
            wave1 = math.sin(frame * 0.1 + x * 0.1) * 3
            wave2 = math.sin(frame * 0.15 + x * 0.05) * 2
            wave3 = math.sin(frame * 0.2 + x * 0.15) * 1.5
            y1 = int(height//2 + wave1)
            y2 = int(height//2 + wave2)
            y3 = int(height//2 + wave3)
            for y in [y1, y2, y3]:
                if 0 <= y < height:
                    chars = ['~', '≈', '∼']
                    grid[y][x] = random.choice(chars)
        print('\n'.join(''.join(row) for row in grid))
        time.sleep(0.1)

def animate_dna_helix():
    width, height = 30, 15
    for frame in range(50):
        clear()
        grid = [[' ' for _ in range(width)] for _ in range(height)]
        for y in range(height):
            angle1 = frame * 0.2 + y * 0.5
            angle2 = angle1 + math.pi
            x1 = int(width//2 + 8 * math.cos(angle1))
            x2 = int(width//2 + 8 * math.cos(angle2))
            if 0 <= x1 < width:
                grid[y][x1] = 'O'
            if 0 <= x2 < width:
                grid[y][x2] = 'O'
            if y % 3 == 0 and 0 <= x1 < width and 0 <= x2 < width:
                start_x = min(x1, x2)
                end_x = max(x1, x2)
                for x in range(start_x + 1, end_x):
                    grid[y][x] = '─'
        print('\n'.join(''.join(row) for row in grid))
        time.sleep(0.15)

def animate_spiral_galaxy():
    width, height = 50, 20
    for frame in range(80):
        clear()
        grid = [[' ' for _ in range(width)] for _ in range(height)]
        center_x, center_y = width // 2, height // 2
        for arm in range(4):
            arm_offset = arm * math.pi / 2
            for r in range(1, min(width//2, height)):
                angle = arm_offset + frame * 0.1 + r * 0.3
                x = int(center_x + r * math.cos(angle))
                y = int(center_y + r * math.sin(angle) * 0.5)
                if 0 <= x < width and 0 <= y < height:
                    if r < 5:
                        grid[y][x] = '●'
                    elif r < 10:
                        grid[y][x] = '◉'
                    elif r < 15:
                        grid[y][x] = '○'
                    else:
                        grid[y][x] = random.choice(['*', '·', '+', '✦'])
        grid[center_y][center_x] = '◯'
        for _ in range(20):
            x = random.randint(0, width - 1)
            y = random.randint(0, height - 1)
            if grid[y][x] == ' ':
                grid[y][x] = random.choice(['·', '‧', '∘'])
        print('\n'.join(''.join(row) for row in grid))
        time.sleep(0.12)

def animate_onkar_formation():
    animate_ascii_reveal("onkar")

# === Main Menu ===
def main():
    animations = {
        '1': ('Orbital Motion', animate_orbit),
        '2': ('Binary Stars', animate_binary_stars),
        '3': ('MONAS Formation', animate_monas_formation),
        '4': ('Devil from Lava', animate_devil_from_lava),
        '5': ('Matrix Rain', animate_matrix_rain),
        '6': ('Bouncing Ball', animate_bouncing_ball),
        '7': ('Berserk Brand', animate_berserk_formation),
        '8': ('Wave Pattern', animate_wave),
        '9': ('DNA Helix', animate_dna_helix),
        '10': ('Spiral Galaxy', animate_spiral_galaxy),
        '11': ('Onkar Formation', animate_onkar_formation),
    }

    parser = argparse.ArgumentParser(description='Animated ASCII Art Collection')
    parser.add_argument('--animation', '-a', choices=list(animations.keys()),
                       help='Choose animation by number')
    parser.add_argument('--list', '-l', action='store_true',
                       help='List all available animations')

    args = parser.parse_args()

    if args.list:
        print("Available Animations:")
        for key, (name, _) in animations.items():
            print(f"  {key}: {name}")
        return

    if args.animation:
        name, func = animations[args.animation]
        print(f"Starting: {name}")
        time.sleep(1)
        func()
        return

    while True:
        clear()
        print("🎨 Animated ASCII Art Collection 🎨")
        print("=" * 40)
        for key, (name, _) in animations.items():
            print(f"  {key}: {name}")
        print("\n  0: Exit")
        print("  r: Random animation")
        print("\nChoose an animation (1-11, r, or 0): ", end="")
        choice = input().strip().lower()
        if choice == '0':
            print("Thanks for watching! 👋")
            break
        elif choice == 'r':
            choice = random.choice(list(animations.keys()))
            name, func = animations[choice]
            print(f"Random selection: {name}")
            time.sleep(1)
            func()
        elif choice in animations:
            name, func = animations[choice]
            print(f"Starting: {name}")
            time.sleep(1)
            func()
        else:
            print("Invalid choice! Press Enter to continue...")
            input()

if __name__ == "__main__":
    main()
