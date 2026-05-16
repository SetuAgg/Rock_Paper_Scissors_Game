# Rock_Paper_Scissors_Game

# Rock, Paper, Scissors GUI Game 🎮

A sleek, interactive graphical user interface (GUI) version of the classic **Rock, Paper, Scissors** game built using Python, Tkinter, and the Pillow (PIL) library. The game features real-time score tracking, responsive visual hand indicators, and instant match status updates.

## 🚀 Features

- **Graphical Interface**: Built with Tkinter for a clean desktop application window.
- **Dynamic Assets**: Custom cropped and optimized hand-gesture images that adjust depending on the player and computer selections.
- **Real-Time Scoreboard**: Automatically updates your score versus the computer's score.
- **Instant Match Feedback**: A centered message line at the bottom highlights wins, losses, and ties immediately.

## 📸 Interface Preview

- **Player Side (Left)**: Shows player hand gesture and current score.
- **Computer Side (Right)**: Shows automated computer choice and computer score.
- **Control Panel**: Easy-to-use buttons to make your move instantly.

---

## 🛠️ Installation & Setup

### 1. Prerequisites
Make sure you have **Python 3.x** installed on your system.

### 2. Clone the Repository
```bash
git clone https://github.com
cd Rock_Paper_Scissors
```

### 3. Install Dependencies
This project uses the **Pillow** library to handle image rendering and automatic resizing:
```bash
pip install Pillow
```

### 4. File Structure
Ensure your project directory looks exactly like this for the file paths to resolve correctly:
```text
Rock_Paper_Scissors/
│
├── rock_paper.py        # Main Python game script
├── README.md            # Project documentation
└── Images/              # Image assets folder
    ├── left_rock.jpg
    ├── left_paper.png
    ├── left_scissor.jpg
    ├── right_rock.jpg
    ├── right_paper.png
    └── right_scissor.jpg
```

---

## 🎮 How to Play

1. Run the Python script from your terminal:
   ```bash
   python rock_paper.py
   ```
2. Click on any of the control buttons (**Rock**, **Paper**, or **Scissors**) at the bottom of the window to lock in your choice.
3. The computer will simultaneously make its random choice.
4. The scoreboard and bottom message bar will instantly update to declare the round winner!

---

## 🛠️ Built With

- **[Python](https://python.org)** - Core programming language.
- **Tkinter** - Built-in GUI framework for layout management.
- **[Pillow (PIL)](https://python-pillow.org)** - Image processing library for resizing and importing game assets.

---
