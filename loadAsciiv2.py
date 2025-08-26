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
            # any non-indented line is treated as header
            if line.strip() and line == line.strip():  
                if current_name and current_lines:
                    arts[current_name.lower()] = current_lines
                current_name = line.strip()
                current_lines = []
            else:
                current_lines.append(line)
        if current_name and current_lines:
            arts[current_name.lower()] = current_lines
    return arts

ASCII_ARTS = load_ascii_art()

# === Shared functions ===
def clear():
    os.system('clear' if os.name == 'posix' else 'cls')

def animate_ascii_reveal(name, hold=2.0):
    """Generic reveal/dissolve animation for any ASCII block."""
    target = ASCII_ARTS[name]
    h, w = len(target), max(len(row) for row in target)
    chaos_chars = list("░▒▓█▄▀▐▌▆▇▉▊▋●◉✦✧*+#@")
    grid = [[random.choice(chaos_chars) for _ in range(w)] for _ in range(h)]

    def display():
        print("\n".join("".join(row) for row in grid))

    positions = [(r, c) for r in range(h) for c in range(len(target[r]))]
    random.shuffle(positions)

    # Start chaos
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

    # Dissolve
    random.shuffle(positions)
    for idx in range(0, len(positions), 5):
        clear()
        for r, c in positions[idx:idx+5]:
            grid[r][c] = random.choice(chaos_chars)
        display()
        time.sleep(0.04)

# === Math/physics-based animations (unchanged examples) ===
def animate_orbit():
    width, height = 20, 10
    for i in range(40):
        clear()
        grid = [[" " for _ in range(width)] for _ in range(height)]
        angle = i * 0.3
        x = int(width // 2 + 7 * math.cos(angle))
        y = int(height // 2 + 4 * math.sin(angle))
        grid[y][x] = "◉"
        grid[height//2][width//2] = "★"
        print("\n".join("".join(row) for row in grid))
        time.sleep(0.2)

# ... keep your other math-based ones here ...

# === Build animation registry ===
def build_animations():
    animations = {
        "1": ("Orbital Motion", animate_orbit),
        # add your other math/physics-based here manually...
    }
    # Now auto-generate asciiArt-based animations
    offset = len(animations) + 1
    for idx, header in enumerate(ASCII_ARTS.keys(), start=offset):
        readable_name = header.title()  # capitalize nicely
        animations[str(idx)] = (f"Animate {readable_name}", 
                                lambda h=header: animate_ascii_reveal(h))
    return animations

# === Main Menu ===
def main():
    animations = build_animations()

    parser = argparse.ArgumentParser(description="Animated ASCII Art Collection")
    parser.add_argument("--animation", "-a", choices=list(animations.keys()),
                       help="Choose animation by number")
    parser.add_argument("--list", "-l", action="store_true",
                       help="List all available animations")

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
        print("\nChoose an animation: ", end="")
        choice = input().strip().lower()
        if choice == "0":
            print("Thanks for watching! 👋")
            break
        elif choice == "r":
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
