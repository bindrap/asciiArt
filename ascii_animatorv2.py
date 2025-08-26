import os
import time
import math
import random
import argparse
from itertools import cycle

# Clear screen
def clear():
    os.system('clear' if os.name == 'posix' else 'cls')

# === Animation 1: Ball orbiting a center ===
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

# === Animation 2: Binary Neutron Stars ===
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

# === Animation 3: Dirt → "MONAS" → Dirt ===
def animate_monas_formation():
    target = [
        "  ███  █   █  ████  █   █  ████  ",
        " █   █ █   █ █    █ █   █ █    █ ",
        " █     █   █ █    █ █   █ █    █ ",
        " █     █████ ██████ █   █ ██████ ",
        " █     █   █ █    █ █   █ █    █ ",
        " █   █ █   █ █    █ █   █ █    █ ",
        "  ███  █   █ █    █  ███  █    █ ",
    ]
    h, w = len(target), len(target[0])
    dirt_chars = list(".,-~:;≡§@#░▒▓█▄▀▟▙▜▛")
    cycle_dirt = cycle(dirt_chars)
    grid = [[next(cycle_dirt) for _ in range(w)] for _ in range(h)]

    def display():
        print('\n'.join(''.join(row) for row in grid))

    positions = [(r, c) for r in range(h) for c in range(w)]
    random.shuffle(positions)

    # Initial dirt
    for r in range(h):
        for c in range(w):
            grid[r][c] = next(cycle_dirt)
    clear()
    display()
    time.sleep(1)

    # Reveal MONAS
    for idx in range(0, len(positions), 3):
        clear()
        for r, c in positions[idx:idx+3]:
            if r < len(target) and c < len(target[r]):
                grid[r][c] = target[r][c]
        display()
        time.sleep(0.05)
    time.sleep(1.5)

    # Return to dirt
    random.shuffle(positions)
    current_dirt = list(".,-~:;░▒▓█▄▀")
    cycle_dirt = cycle(current_dirt)
    for idx in range(0, len(positions), 4):
        clear()
        for r, c in positions[idx:idx+4]:
            grid[r][c] = next(cycle_dirt)
        display()
        time.sleep(0.04)
    time.sleep(0.5)

# === Animation 4: Devil rising from lava ===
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

        # Draw lava (sin wave + random flicker)
        for x in range(width):
            wave_height = int(10 - (lava_wave[x % len(lava_wave)] + math.sin(frame * 0.3 + x * 0.2) * 1.5))
            wave_height = max(0, min(height - 1, wave_height))
            for y in range(wave_height, height):
                if y < height:
                    grid[y][x] = random.choice(['█', '▓', '▒', '░', '*'])

        # Move devil up from bottom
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

        # Add floating embers
        for _ in range(5):
            x = random.randint(0, width - 1)
            y = random.randint(0, height // 2)
            if 0 <= y < height:
                grid[y][x] = random.choice(['*', '+', '✦'])

        print('\n'.join(''.join(row) for row in grid))
        time.sleep(0.15)

# === Animation 5: Matrix Rain ===
def animate_matrix_rain():
    width, height = 50, 15
    chars = "アイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤユヨラリルレロワヲン0123456789"
    
    # Initialize columns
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
            # Draw the column
            for i, char in enumerate(col['chars']):
                y = col['y'] + i
                if 0 <= y < height:
                    grid[y][x] = char
            
            # Move column down
            col['y'] += col['speed']
            
            # Reset column if it's off screen
            if col['y'] > height + len(col['chars']):
                col['y'] = random.randint(-height, -5)
                col['speed'] = random.choice([1, 2, 3])
                col['chars'] = [random.choice(chars) for _ in range(random.randint(5, 15))]
        
        print('\n'.join(''.join(row) for row in grid))
        time.sleep(0.1)

# === Animation 6: Bouncing Ball ===
def animate_bouncing_ball():
    width, height = 30, 12
    x, y = width // 2, height // 2
    dx, dy = 1, 1
    
    for frame in range(60):
        clear()
        grid = [[' ' for _ in range(width)] for _ in range(height)]
        
        # Draw borders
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
        
        # Ball physics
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

# === Animation 7: Berserk Brand Formation ===
def animate_berserk_formation():
    """Animate the Brand of Sacrifice from Berserk forming from darkness, then dissolving"""
    target = [
        "         ▄▄█▄▄         ",
        "        ▄██▀██▄        ",
        "       ▄██▀▄▀██▄       ",
        "      ▄██▀▄██▄▀██▄     ",
        "     ▄██▀▄████▄▀██▄    ",
        "    ▄██▀▄██████▄▀██▄   ",
        "   ▄██▀▄████████▄▀██▄  ",
        "  ▄██▀▄██████████▄▀██▄ ",
        " ▄██▀▄████████████▄▀██▄",
        "▄██▀▄██████████████▄▀██",
        "██▀▄████████████████▄▀█",
        "█▀▄██████████████████▄▀",
        "█▄▀██████████████████▀▄",
        "██▄▀████████████████▀▄█",
        "▀██▄▀██████████████▀▄██",
        " ▀██▄▀████████████▀▄██▀",
        "  ▀██▄▀██████████▀▄██▀ ",
        "   ▀██▄▀████████▀▄██▀  ",
        "    ▀██▄▀██████▀▄██▀   ",
        "     ▀██▄▀████▀▄██▀    ",
        "      ▀██▄▀██▀▄██▀     ",
        "       ▀██▄▀▀▄██▀      ",
        "        ▀██▄██▀        ",
        "         ▀▀█▀▀         "
    ]
    
    h, w = len(target), len(target[0])
    chaos_chars = list("░▒▓█▄▀▐▌▆▇▉▊▋●○◐◑◒◓◔◕⬢⬣⬡⬠⬟⬜⬛")
    blood_chars = list("▓█▉▊▋●◉⬢⬣▄▀")
    
    grid = [[random.choice(chaos_chars) for _ in range(w)] for _ in range(h)]

    def display():
        print('\n'.join(''.join(row) for row in grid))

    positions = [(r, c) for r in range(h) for c in range(w)]
    random.shuffle(positions)

    # Initial chaotic darkness
    for r in range(h):
        for c in range(w):
            grid[r][c] = random.choice(chaos_chars)
    clear()
    display()
    time.sleep(1.5)

    # Form the Brand of Sacrifice from the center outward
    center_r, center_c = h // 2, w // 2
    positions.sort(key=lambda pos: ((pos[0] - center_r) ** 2 + (pos[1] - center_c) ** 2))
    
    for idx in range(0, len(positions), 2):
        clear()
        for r, c in positions[idx:idx+2]:
            if r < len(target) and c < len(target[r]):
                grid[r][c] = target[r][c]
        display()
        time.sleep(0.08)
    
    # Hold the complete brand
    time.sleep(2.0)

    # Dissolve into blood and chaos - start from edges
    positions.sort(key=lambda pos: -((pos[0] - center_r) ** 2 + (pos[1] - center_c) ** 2))
    
    for idx in range(0, len(positions), 3):
        clear()
        for r, c in positions[idx:idx+3]:
            grid[r][c] = random.choice(blood_chars)
        
        # Add some flickering blood effects
        for _ in range(5):
            fr, fc = random.randint(0, h-1), random.randint(0, w-1)
            grid[fr][fc] = random.choice(['█', '▓', '▒', '●'])
        
        display()
        time.sleep(0.06)
    
    # Final chaos
    for _ in range(8):
        clear()
        for r in range(h):
            for c in range(w):
                grid[r][c] = random.choice(chaos_chars)
        display()
        time.sleep(0.15)
    
    time.sleep(0.5)

# === Animation 8: Wave Pattern ===
def animate_wave():
    width, height = 60, 15
    
    for frame in range(60):
        clear()
        grid = [[' ' for _ in range(width)] for _ in range(height)]
        
        for x in range(width):
            # Create multiple sine waves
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

# === Animation 9: DNA Helix ===
def animate_dna_helix():
    width, height = 30, 15
    
    for frame in range(50):
        clear()
        grid = [[' ' for _ in range(width)] for _ in range(height)]
        
        for y in range(height):
            # Create double helix
            angle1 = frame * 0.2 + y * 0.5
            angle2 = angle1 + math.pi
            
            x1 = int(width//2 + 8 * math.cos(angle1))
            x2 = int(width//2 + 8 * math.cos(angle2))
            
            if 0 <= x1 < width:
                grid[y][x1] = 'O'
            if 0 <= x2 < width:
                grid[y][x2] = 'O'
            
            # Connect with bonds every few positions
            if y % 3 == 0 and 0 <= x1 < width and 0 <= x2 < width:
                start_x = min(x1, x2)
                end_x = max(x1, x2)
                for x in range(start_x + 1, end_x):
                    grid[y][x] = '─'
        
        print('\n'.join(''.join(row) for row in grid))
        time.sleep(0.15)

# === Animation 10: Spiral Galaxy ===
def animate_spiral_galaxy():
    """Create a rotating spiral galaxy animation"""
    width, height = 50, 20
    
    for frame in range(80):
        clear()
        grid = [[' ' for _ in range(width)] for _ in range(height)]
        
        center_x, center_y = width // 2, height // 2
        
        # Create multiple spiral arms
        for arm in range(4):  # 4 spiral arms
            arm_offset = arm * math.pi / 2
            
            for r in range(1, min(width//2, height)):
                # Spiral equation
                angle = arm_offset + frame * 0.1 + r * 0.3
                x = int(center_x + r * math.cos(angle))
                y = int(center_y + r * math.sin(angle) * 0.5)  # Flatten for better ASCII display
                
                if 0 <= x < width and 0 <= y < height:
                    # Vary star brightness based on position
                    if r < 5:
                        grid[y][x] = '●'
                    elif r < 10:
                        grid[y][x] = '◉'
                    elif r < 15:
                        grid[y][x] = '○'
                    else:
                        grid[y][x] = random.choice(['*', '·', '+', '✦'])
        
        # Add central black hole
        grid[center_y][center_x] = '◯'
        
        # Add some random background stars
        for _ in range(20):
            x = random.randint(0, width - 1)
            y = random.randint(0, height - 1)
            if grid[y][x] == ' ':
                grid[y][x] = random.choice(['·', '‧', '∘'])
        
        print('\n'.join(''.join(row) for row in grid))
        time.sleep(0.12)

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
        '10': ('Spiral Galaxy', animate_spiral_galaxy)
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
        print("\nChoose an animation (1-10, r, or 0): ", end="")
        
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
    try:
        main()
    except KeyboardInterrupt:
        clear()
        print("\n🎬 Animation stopped. Goodbye! 🎬")