# 🎨 ASCII Animator v2 — README

## 📖 Overview

This project is an **animated ASCII art collection** that runs in the terminal. It includes a variety of animations ranging from abstract effects (waves, DNA helix, spiral galaxy) to textual logo formations (MONAS, Berserk Brand, Onkar). The animations use **pure Python** with standard libraries and carefully designed ASCII art loaded from `asciiArt.txt`.

The program can be run in two modes:

* **Interactive Menu** — Select animations from a numbered list or randomize.
* **Command-Line Mode** — Run a specific animation directly via CLI arguments.

---

## 🚀 Running the Program

```bash
python ascii_animatorv2.py           # interactive menu
python ascii_animatorv2.py -l        # list all animations
python ascii_animatorv2.py -a 3      # run MONAS Formation directly
```

---

## 🏗️ Code Architecture

The project is structured around **self-contained animation functions**. Each animation follows this general pattern:

1. **Clear the screen** (`clear()`) at each frame.
2. **Initialize a grid** of characters (2D list of strings).
3. **Compute positions** of objects, symbols, or art using math/random.
4. **Draw characters** into the grid.
5. **Render the grid** by joining rows into strings.
6. **Control frame rate** using `time.sleep()`.

Animations vary in complexity: some use **trigonometry**, others use **random chaos-to-order transformations**.

---

## 🖼️ ASCII Art Integration

Unlike the original version, v2 loads ASCII art dynamically:

* All logos (`MONAS`, `Berserk Brand`, `Onkar`) are stored in `asciiArt.txt`.
* The loader parses section headers and associates them with their ASCII blocks.
* This separation ensures **clean code** and **easy extension** — just add more blocks to `asciiArt.txt`.

The shared function **`animate_ascii_reveal(name)`**:

* Starts with noise/chaos characters.
* Gradually replaces them with target ASCII art.
* Holds the finished logo for a moment.
* Dissolves back into chaos.

This technique provides a **theatrical reveal effect**.

---

## ⚙️ Animation Functions

### 1. `animate_orbit()`

* Simulates a **ball orbiting a star**.
* Uses `cos()` and `sin()` to calculate circular motion.
* Draws orbiting `◉` around central `★`.

### 2. `animate_binary_stars()`

* Depicts **two neutron stars** orbiting around a gravitational center.
* One star `⊛`, the other `⊗`, with a central `●`.
* Positions updated with offset angles (`angle + π`).

### 3. `animate_monas_formation()`

* Pulls MONAS logo from `asciiArt.txt`.
* Uses **reveal/dissolve** algorithm.

### 4. `animate_devil_from_lava()`

* Devil ASCII rises from lava.
* Lava simulated with sine wave + random flicker.
* Embers (`*`, `+`, `✦`) randomly added for atmosphere.
* Vertical translation animates devil rising frame by frame.

### 5. `animate_matrix_rain()`

* Inspired by *The Matrix*.
* Columns of random katakana/number glyphs fall at variable speeds.
* Columns reset randomly for infinite rain.

### 6. `animate_bouncing_ball()`

* A ball `●` bounces inside a **box with borders**.
* Implements simple collision detection + velocity inversion.

### 7. `animate_berserk_formation()`

* Displays the **Brand of Sacrifice** logo from `asciiArt.txt`.
* Uses same chaos-to-order reveal system.

### 8. `animate_wave()`

* Overlays **multiple sine waves**.
* Characters (`~`, `≈`, `∼`) give illusion of liquid flow.

### 9. `animate_dna_helix()`

* Simulates **double helix** using `cos()` offsets.
* Bonds drawn with `─` every 3rd line.

### 10. `animate_spiral_galaxy()`

* Generates a **galactic spiral** with arms rotating.
* Multiple rings of stars (`●`, `◉`, `○`, `✦`) vary brightness.
* Random `·`, `‧`, `∘` sprinkled as background stars.

### 11. `animate_onkar_formation()`

* Reveals **Onkar logo** from `asciiArt.txt`.
* Same structured reveal as MONAS/Berserk, but with larger art.

---

## 🧰 Techniques in ASCII Animation

1. **Noise-to-Order Transition**

   * Used in `animate_ascii_reveal` (logos).
   * Creates suspense by beginning with chaotic static.
   * Gradually converges into recognizable ASCII art.

2. **Math-Driven Motion**

   * Orbit, Binary Stars, DNA Helix, Spiral Galaxy rely on `sin()` & `cos()`.
   * Periodic waves modeled with trigonometric functions.

3. **Physics Simulation (Simplified)**

   * Bouncing ball uses velocity vectors and collision response.

4. **Randomness for Naturalism**

   * Lava flicker, matrix glyphs, and background stars use `random.choice()`.

5. **Frame Control**

   * `time.sleep()` balances speed vs. smoothness.
   * Lower sleep = faster but flickery.
   * Higher sleep = cinematic pacing.

---

## 🔧 Adding New Animations

1. Add ASCII art (if applicable) to `asciiArt.txt`.
2. Create a function (`animate_mything()`).
3. Insert into `animations` dict in `main()`.

---

## 🛑 Limitations

* ASCII animations depend on terminal font and size.
* Too small a terminal will clip frames.
* Performance may vary on slower systems.

---

## 🏁 Closing Notes

This project demonstrates how far **creativity + math + ASCII** can go without any external libraries. Every animation was designed to explore a different **visual illusion technique** in plain text.

> ⚡ Themed logos (MONAS, Berserk, Onkar) now render **exactly** as provided in `asciiArt.txt`, fixing earlier alignment issues.
