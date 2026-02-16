"""
Monty Hall Problem Simulator and Analysis

The Monty Hall Problem is a famous probability puzzle:
- There are 3 doors: behind one is a prize (car), behind two are goats
- You pick a door
- The host opens one of the remaining doors that has a goat
- You must decide: switch or stay?

This script demonstrates that switching wins ~2/3 of the time,
while staying wins ~1/3 of the time.
"""

import random
import numpy as np
import matplotlib.pyplot as plt
from collections import defaultdict


class MontyHallSimulator:
    """Simulates the Monty Hall problem and tracks results."""
    
    def __init__(self, num_simulations=10000):
        """
        Initialize the simulator.
        
        Args:
            num_simulations: Number of times to run the simulation
        """
        self.num_simulations = num_simulations
        self.switch_wins = 0
        self.stay_wins = 0
        self.switch_results = []
        self.stay_results = []
    
    def run_single_game(self):
        """
        Run a single Monty Hall game.
        
        Returns:
            tuple: (switch_win, stay_win) - boolean values indicating wins
        """
        # Setup: 3 doors (0, 1, 2). One has a car (1), two have goats (0)
        doors = [0, 0, 1]  # 0 = goat, 1 = car
        random.shuffle(doors)
        
        # Player makes an initial choice
        player_choice = random.randint(0, 2)
        
        # Host opens one of the remaining doors with a goat
        # The host must avoid the player's choice and cannot open the car door
        available_to_open = [i for i in range(3) if i != player_choice and doors[i] == 0]
        host_opens = random.choice(available_to_open)
        
        # The remaining unopened door (neither player nor host chose)
        remaining_door = [i for i in range(3) if i != player_choice and i != host_opens][0]
        
        # Strategy 1: STAY with original choice
        stay_win = (doors[player_choice] == 1)
        
        # Strategy 2: SWITCH to the remaining unopened door
        switch_win = (doors[remaining_door] == 1)
        
        return switch_win, stay_win
    
    def run_simulation(self):
        """Run the complete simulation."""
        print(f"Running {self.num_simulations} simulations of the Monty Hall problem...\n")
        
        for _ in range(self.num_simulations):
            switch_win, stay_win = self.run_single_game()
            self.switch_results.append(switch_win)
            self.stay_results.append(stay_win)
            
            if switch_win:
                self.switch_wins += 1
            if stay_win:
                self.stay_wins += 1
    
    def get_statistics(self):
        """
        Calculate and return statistics from the simulation.
        
        Returns:
            dict: Statistics including win rates and counts
        """
        switch_win_rate = (self.switch_wins / self.num_simulations) * 100
        stay_win_rate = (self.stay_wins / self.num_simulations) * 100
        
        stats = {
            'simulations': self.num_simulations,
            'switch_wins': self.switch_wins,
            'switch_win_rate': switch_win_rate,
            'stay_wins': self.stay_wins,
            'stay_win_rate': stay_win_rate,
            'theoretical_switch': 2/3 * 100,  # Theoretical: 66.67%
            'theoretical_stay': 1/3 * 100,     # Theoretical: 33.33%
        }
        return stats
    
    def print_statistics(self):
        """Print formatted statistics to console."""
        stats = self.get_statistics()
        
        print("=" * 60)
        print("MONTY HALL PROBLEM - SIMULATION RESULTS")
        print("=" * 60)
        print(f"\nTotal Simulations: {stats['simulations']:,}\n")
        
        print("SWITCHING STRATEGY:")
        print(f"  Wins: {stats['switch_wins']:,}")
        print(f"  Win Rate: {stats['switch_win_rate']:.2f}%")
        print(f"  Theoretical: {stats['theoretical_switch']:.2f}%\n")
        
        print("STAYING STRATEGY:")
        print(f"  Wins: {stats['stay_wins']:,}")
        print(f"  Win Rate: {stats['stay_win_rate']:.2f}%")
        print(f"  Theoretical: {stats['theoretical_stay']:.2f}%\n")
        
        print("CONCLUSION:")
        advantage = stats['switch_win_rate'] - stats['stay_win_rate']
        print(f"  Switching is {advantage:.2f} percentage points better!")
        print("=" * 60)


def plot_win_rates(stats):
    """
    Create a bar chart comparing switch vs stay win rates.
    
    Args:
        stats: Dictionary of statistics from the simulation
    """
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    # Plot 1: Simulated vs Theoretical Win Rates
    strategies = ['Switch', 'Stay']
    simulated = [stats['switch_win_rate'], stats['stay_win_rate']]
    theoretical = [stats['theoretical_switch'], stats['theoretical_stay']]
    
    x = np.arange(len(strategies))
    width = 0.35
    
    ax1 = axes[0]
    bars1 = ax1.bar(x - width/2, simulated, width, label='Simulated', alpha=0.8, color='steelblue')
    bars2 = ax1.bar(x + width/2, theoretical, width, label='Theoretical', alpha=0.8, color='coral')
    
    ax1.set_ylabel('Win Rate (%)', fontsize=12, fontweight='bold')
    ax1.set_title('Win Rate Comparison: Switch vs Stay', fontsize=14, fontweight='bold')
    ax1.set_xticks(x)
    ax1.set_xticklabels(strategies)
    ax1.legend()
    ax1.set_ylim(0, 75)
    ax1.grid(axis='y', alpha=0.3)
    
    # Add value labels on bars
    for bar in bars1:
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f}%', ha='center', va='bottom', fontsize=10)
    for bar in bars2:
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f}%', ha='center', va='bottom', fontsize=10)
    
    # Plot 2: Actual Win Counts
    wins = [stats['switch_wins'], stats['stay_wins']]
    losses = [stats['simulations'] - stats['switch_wins'], 
              stats['simulations'] - stats['stay_wins']]
    
    ax2 = axes[1]
    bars_wins = ax2.bar(strategies, wins, label='Wins', alpha=0.8, color='green')
    bars_losses = ax2.bar(strategies, losses, bottom=wins, label='Losses', alpha=0.8, color='red')
    
    ax2.set_ylabel('Count', fontsize=12, fontweight='bold')
    ax2.set_title(f'Total Wins/Losses ({stats["simulations"]:,} trials)', fontsize=14, fontweight='bold')
    ax2.legend()
    ax2.grid(axis='y', alpha=0.3)
    
    # Add count labels
    for i, (win, loss) in enumerate(zip(wins, losses)):
        ax2.text(i, win/2, f'{win:,}', ha='center', va='center', fontsize=11, fontweight='bold', color='white')
        ax2.text(i, win + loss/2, f'{loss:,}', ha='center', va='center', fontsize=11, fontweight='bold', color='white')
    
    plt.tight_layout()
    plt.savefig('monty_hall_comparison.png', dpi=300, bbox_inches='tight')
    print("\n✓ Saved: monty_hall_comparison.png")
    plt.show()


def plot_convergence(switch_results, stay_results):
    """
    Plot how the win rates converge to theoretical values as simulations increase.
    
    Args:
        switch_results: List of boolean results for switch strategy
        stay_results: List of boolean results for stay strategy
    """
    # Calculate cumulative win rates
    switch_cumsum = np.cumsum(switch_results)
    stay_cumsum = np.cumsum(stay_results)
    sample_sizes = np.arange(1, len(switch_results) + 1)
    
    switch_rates = (switch_cumsum / sample_sizes) * 100
    stay_rates = (stay_cumsum / sample_sizes) * 100
    
    plt.figure(figsize=(12, 6))
    
    # Plot cumulative win rates
    plt.plot(sample_sizes, switch_rates, label='Switch Strategy', linewidth=2, color='steelblue')
    plt.plot(sample_sizes, stay_rates, label='Stay Strategy', linewidth=2, color='coral')
    
    # Add theoretical lines
    plt.axhline(y=66.67, color='steelblue', linestyle='--', linewidth=1.5, alpha=0.7, label='Theoretical Switch (66.67%)')
    plt.axhline(y=33.33, color='coral', linestyle='--', linewidth=1.5, alpha=0.7, label='Theoretical Stay (33.33%)')
    
    plt.xlabel('Number of Simulations', fontsize=12, fontweight='bold')
    plt.ylabel('Win Rate (%)', fontsize=12, fontweight='bold')
    plt.title('Convergence to Theoretical Probability', fontsize=14, fontweight='bold')
    plt.legend(loc='best')
    plt.grid(True, alpha=0.3)
    plt.ylim(0, 100)
    
    plt.tight_layout()
    plt.savefig('monty_hall_convergence.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: monty_hall_convergence.png")
    plt.show()


def plot_probability_distribution():
    """
    Create a visual explanation of the Monty Hall problem probabilities.
    """
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    # Initial choice probabilities
    ax1 = axes[0]
    initial_labels = ['Your Door\n(1/3 chance of car)', 'Other Doors\n(2/3 chance of car)']
    initial_values = [1/3, 2/3]
    colors1 = ['#ff9999', '#90ee90']
    
    bars1 = ax1.bar(initial_labels, initial_values, color=colors1, alpha=0.8, edgecolor='black', linewidth=2)
    ax1.set_ylabel('Probability', fontsize=12, fontweight='bold')
    ax1.set_title('Initial Choice (Before Host Opens Door)', fontsize=13, fontweight='bold')
    ax1.set_ylim(0, 1)
    
    for bar, val in zip(bars1, initial_values):
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height/2,
                f'{val:.1%}', ha='center', va='center', fontsize=14, fontweight='bold')
    
    # After host opens a door
    ax2 = axes[1]
    final_labels = ['Stay with Your Door', 'Switch to Other Door']
    final_values = [1/3, 2/3]
    colors2 = ['#ff9999', '#90ee90']
    
    bars2 = ax2.bar(final_labels, final_values, color=colors2, alpha=0.8, edgecolor='black', linewidth=2)
    ax2.set_ylabel('Probability of Winning', fontsize=12, fontweight='bold')
    ax2.set_title('After Host Opens a Door (Goat Revealed)', fontsize=13, fontweight='bold')
    ax2.set_ylim(0, 1)
    
    for bar, val in zip(bars2, final_values):
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height/2,
                f'{val:.1%}', ha='center', va='center', fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('monty_hall_probability.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: monty_hall_probability.png")
    plt.show()


def main():
    """Main execution function."""
    # Run the simulation with 10,000 trials
    simulator = MontyHallSimulator(num_simulations=10000)
    simulator.run_simulation()
    
    # Get and print statistics
    stats = simulator.get_statistics()
    simulator.print_statistics()
    
    # Create visualizations
    print("\nGenerating visualizations...")
    plot_win_rates(stats)
    plot_convergence(simulator.switch_results, simulator.stay_results)
    plot_probability_distribution()
    
    print("\nAll plots generated successfully!")


if __name__ == "__main__":
    main()
