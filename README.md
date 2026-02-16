# Monty Hall Problem Simulator

A comprehensive Python simulator and statistical analysis of the famous **Monty Hall Problem**, with interactive visualizations and detailed explanations.

## 🎯 Overview

The Monty Hall Problem is a classic probability puzzle that illustrates how human intuition often fails in probabilistic scenarios:

- **Setup**: There are 3 doors—behind one is a prize (car), behind two are goats
- **Your Choice**: You pick one door
- **Host Reveals**: The host opens one of the remaining doors, revealing a goat
- **Decision**: You must decide whether to **stay** with your original choice or **switch** to the other unopened door

### The Paradox
Counterintuitively, **switching gives you a 2/3 chance of winning**, while staying only gives you a 1/3 chance. This violates most people's intuition and is why it's called a paradox.

## 🚀 Features

### Simulation
- **10,000 simulations** of the Monty Hall game
- Tracks both strategies: switching and staying
- Compares simulated results with theoretical probabilities
- Highly accurate implementation following game rules

### Analysis & Statistics
- Win/loss counts for both strategies
- Calculated win rates vs. theoretical probabilities
- Confidence in the difference between strategies
- Detailed console output

### Visualizations
Three comprehensive plots are generated:

1. **Win Rate Comparison** - Bar charts showing simulated vs theoretical success rates
2. **Convergence Plot** - Shows how results converge to theoretical values as simulation count increases
3. **Probability Distribution** - Visual explanation of why switching is better

## 📊 Results

Running 10,000 simulations typically yields:

```
SWITCHING STRATEGY:
  Wins: ~6,670 out of 10,000
  Win Rate: ~66.70%
  Theoretical: 66.67%

STAYING STRATEGY:
  Wins: ~3,330 out of 10,000
  Win Rate: ~33.30%
  Theoretical: 33.33%

CONCLUSION:
  Switching is ~33.40 percentage points better!
```

## 📋 Requirements

- Python 3.7+
- NumPy
- Matplotlib

## 🔧 Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/monty-hall-problem.git
cd monty-hall-problem
```

2. Create a virtual environment (optional but recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## ▶️ Usage

Run the simulator:
```bash
python monty_hall.py
```

This will:
1. Run 10,000 simulations of the Monty Hall game
2. Print detailed statistics to the console
3. Generate three visualization images (PNG format)

### Generated Files

When you run the simulator, three visualization images are created:

#### 1. Win Rate Comparison
**File**: `monty_hall_comparison.png`

Shows two charts:
- **Left**: Bar chart comparing simulated vs theoretical win rates for both strategies
- **Right**: Stacked bar chart showing total wins (green) vs losses (red) across 10,000 trials

![Win Rate Comparison](monty_hall_comparison.png)

#### 2. Convergence to Theoretical Values
**File**: `monty_hall_convergence.png`

Demonstrates how the simulated win rates converge to theoretical probabilities as the number of simulations increases. Shows:
- Blue line: Switch strategy converging to 66.67%
- Orange line: Stay strategy converging to 33.33%
- Dashed lines: Theoretical probability targets

![Convergence Plot](monty_hall_convergence.png)

#### 3. Probability Distribution
**File**: `monty_hall_probability.png`

Visual explanation of why switching is better:
- **Left**: Initial choice probabilities (1/3 vs 2/3)
- **Right**: Probabilities after host opens a door

![Probability Distribution](monty_hall_probability.png)

## 📖 Understanding the Code

### Main Components

**MontyHallSimulator Class**
- `run_single_game()` - Simulates one round of the game
- `run_simulation()` - Runs all simulations
- `get_statistics()` - Calculates win rates and statistics
- `print_statistics()` - Displays formatted results

**Visualization Functions**
- `plot_win_rates()` - Creates comparison charts
- `plot_convergence()` - Shows convergence to theoretical values
- `plot_probability_distribution()` - Explains the probability logic

## 🔬 Mathematical Explanation

### Why Switching Wins 2/3 of the Time

**Initial Setup:**
- Your door has 1/3 probability of having the car
- The other two doors collectively have 2/3 probability

**After Host Opens a Door:**
- The host always opens a door with a goat
- This doesn't change the probability that YOUR door has the car (still 1/3)
- But the remaining unopened door now contains the 2/3 probability

**Decision:**
- **Stay**: Win if your initial choice was correct = 1/3 chance
- **Switch**: Win if your initial choice was wrong = 2/3 chance

## 📈 Code Structure

```
monty-hall-problem/
├── monty_hall.py          # Main simulation script
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── LICENSE               # MIT License
└── .gitignore           # Git ignore rules
```

## 🎓 Educational Use

This project is perfect for:
- Learning about probability and statistics
- Understanding simulation-based analysis
- Data visualization with Matplotlib
- Python best practices and clean code
- Teaching counterintuitive probability concepts

## 🔗 References

- [Monty Hall Problem - Wikipedia](https://en.wikipedia.org/wiki/Monty_Hall_problem)
- [Marilyn vos Savant's Original Column](https://en.wikipedia.org/wiki/Marilyn_vos_Savant#The_Monty_Hall_problem)
- [Interactive Simulation](https://en.wikipedia.org/wiki/Monty_Hall_problem#On_the_World_Wide_Web)

## 💡 Tips for Customization

To modify the simulation:

1. **Change number of simulations**: Edit the parameter in `main()`:
   ```python
   simulator = MontyHallSimulator(num_simulations=50000)
   ```

2. **Customize visualizations**: Modify colors, sizes, and styles in plotting functions

3. **Export data**: Add functionality to save results to CSV or JSON

## 🐛 Troubleshooting

**Issue**: Plots don't display
- **Solution**: Ensure Matplotlib is properly installed and your environment supports GUI output

**Issue**: Import errors
- **Solution**: Run `pip install -r requirements.txt` to install all dependencies

**Issue**: Permission denied when running
- **Solution**: Ensure the script has execute permissions: `chmod +x monty_hall.py`

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

Created as an educational demonstration of probability and Python programming.

## 🙏 Acknowledgments

- The original Monty Hall Problem was popularized by Marilyn vos Savant
- Mathematical foundations in probability theory
- Community feedback and contributions

---

**Note**: This simulation uses Python's `random` module. For cryptographic randomness, consider using `secrets` module instead.
