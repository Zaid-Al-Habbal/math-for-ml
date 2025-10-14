import numpy as np
from datetime import timedelta, date
import matplotlib.pyplot as plt
import seaborn as sns
import ipywidgets as widgets
from ipywidgets import interact_manual
import pandas as pd
from IPython.display import display
from ipywidgets import HBox, VBox
import matplotlib.gridspec as gridspec
import json
from scipy import stats
from scipy.stats import norm
from sklearn.inspection import permutation_importance


class your_bday:
    def __init__(self) -> None:
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
        
        self.fig = fig
        self.ax = ax1
        self.ax_hist = ax2
        self.dates = [
            (date(2015, 1, 1) + timedelta(days=n)).strftime("%m-%d") for n in range(365)
        ]
        self.match = False
        self.bday_str = None
        self.bday_index = None
        self.n_students = 0
        self.history = []
        self.bday_picker = widgets.DatePicker(description="Pick your bday", disabled=False, style={'description_width': 'initial'})
        self.start_button = widgets.Button(description="Simulate!")

        display(self.bday_picker)
        display(self.start_button)

        self.start_button.on_click(self.on_button_clicked)

    def on_button_clicked(self, b):
        self.match = False
        self.n_students = 0

        self.get_bday()
        self.add_students()

    def get_bday(self):
        try:
            self.bday_str = self.bday_picker.value.strftime("%m-%d")
        except AttributeError:
            self.ax.set_title(f"Input a valid date and try again!")
            return
        self.bday_index = self.dates.index(self.bday_str)


    def generate_bday(self):
        # gen_bdays = np.random.randint(0, 365, (n_people))
        gen_bday = np.random.randint(0, 365)
        # if not np.isnan(self.y[gen_bday]):
        if gen_bday == self.bday_index:
            self.match = True
    
    def add_students(self):

        if not self.bday_str:
            return

        while True:
            if self.match:
                self.history.append(self.n_students)
#                 print(f"Match found. It took {self.n_students} students to get a match")
                n_runs = [i for i in range(len(self.history))]
                self.ax.scatter(n_runs, self.history)
                # counts, bins = np.histogram(self.history)
                # plt.stairs(counts, bins)
                # self.ax_hist.hist(bins[:-1], bins, weights=counts)
                self.ax_hist.clear()
                sns.histplot(data=self.history, ax=self.ax_hist, bins=16)
                # plt.show()
                break

            self.generate_bday()
            self.n_students += 1
            self.ax.set_title(f"Match found. It took {self.n_students} students.\nNumber of runs: {len(self.history)+1}")
            # self.fig.canvas.draw()
            # self.fig.canvas.flush_events()


big_classroom_sizes = [*range(1,1000, 5)]
small_classroom_sizes = [*range(1, 80)]

def plot_simulated_probs(sim_probs, class_size):
    fig, ax = plt.subplots(1, 1, figsize=(10, 4))
#     ax.scatter(class_size, sim_probs)
    sns.scatterplot(x=class_size, y=sim_probs, ax=ax, label="simulated probabilities")
    ax.set_ylabel("Simulated Probability")
    ax.set_xlabel("Classroom Size")
    ax.set_title("Probability vs Number of Students")
    ax.plot([0, max(class_size)], [0.5, 0.5], color='red', label="p = 0.5")
    ax.grid(which = 'minor', color = '#EEEEEE', linewidth = 0.8)
    ax.minorticks_on()
    ax.legend()
    plt.show()

    
    
class third_bday_problem:
    def __init__(self) -> None:
        fig, axes = plt.subplot_mosaic(
            [["top row", "top row"], ["bottom left", "bottom right"]], figsize=(10, 8)
        )
        self.fig = fig
        self.ax = axes["top row"]
        self.count_ax = axes["bottom left"]
        self.ax_hist = axes["bottom right"]
        self.ax.spines["top"].set_color("none")
        self.ax.spines["right"].set_color("none")
        self.ax.spines["left"].set_color("none")
        self.ax.get_yaxis().set_visible(False)
        x = np.arange(365)
        y = np.zeros((365,))
        y[y == 0] = np.nan

        y_match = np.zeros((365,))
        y_match[y_match == 0] = np.nan

        self.x = x
        self.y = y
        self.y_match = y_match
        self.match = False
        self.n_students = 0

        self.dates = [
            (date(2015, 1, 1) + timedelta(days=n)).strftime("%m-%d") for n in range(365)
        ]
        self.month_names = [
            "January",
            "February",
            "March",
            "April",
            "May",
            "June",
            "July",
            "August",
            "September",
            "October",
            "November",
            "December",
        ]

        self.history = []
        self.match_index = None
        self.match_str = None

        self.cpoint = self.fig.canvas.mpl_connect("button_press_event", self.on_button_clicked)

        # self.start_button = widgets.Button(description="Simulate!")

        # display(self.start_button)

        # self.start_button.on_click(self.on_button_clicked)

    def generate_bday(self):
        gen_bday = np.random.randint(0, 365)

        if not np.isnan(self.y[gen_bday]):
            self.match_index = gen_bday
            self.match_str = self.dates[gen_bday]
            self.y_match[gen_bday] = 1
            self.match = True

        self.y[gen_bday] = 0.5

    def on_button_clicked(self, event):
        if event.inaxes in [self.ax]:
            self.new_run()
            self.add_students()

    def add_students(self):

        while True:
            if self.match:
                self.history.append(self.n_students)
                n_runs = [i for i in range(len(self.history))]
                self.count_ax.scatter(n_runs, self.history)
                self.count_ax.set_ylabel("# of students")
                self.count_ax.set_xlabel("# of simulations")

                month_str = self.month_names[int(self.match_str.split("-")[0]) - 1]
                day_value = self.match_str.split("-")[1]
                self.ax.set_title(
                    f"Match found for {month_str} {day_value}\nIt took {self.n_students} students to get a match"
                )
                self.ax_hist.clear()
                sns.histplot(data=self.history, ax=self.ax_hist, bins="auto")
                break

            self.generate_bday()
            self.n_students += 1
            self.ax.set_title(f"Number of students: {self.n_students}")

            self.fig.canvas.draw()
            self.fig.canvas.flush_events()

            if not np.isnan(self.y_match).all():
                markerline, stemlines, baseline = self.ax.stem(
                    self.x, self.y_match, markerfmt="*"
                )
                plt.setp(markerline, color="green")
                plt.setp(stemlines, "color", plt.getp(markerline, "color"))
                plt.setp(stemlines, "linestyle", "dotted")
            self.ax.stem(self.x, self.y, markerfmt="o")

    def new_run(self):
        y = np.zeros((365,))
        y[y == 0] = np.nan
        y_match = np.zeros((365,))
        y_match[y_match == 0] = np.nan
        self.y_match = y_match
        self.y = y
        self.n_students = 0
        self.match = False
        self.ax.clear()



class MontyHallGame:
    def __init__(self) -> None:
        # Create figure and axes
        self.fig, (self.ax, self.results_ax) = plt.subplots(1, 2, figsize=(10, 4))

        # Track statistics
        self.memory_wins = {"switch": 0, "stay": 0}
        self.memory_games = {"switch": 0, "stay": 0}
        self.games_finished = 0

        # Door positions (for text placement)
        self.prize_coordinates = [-0.15, 0.85, 1.85]

        # Initialize game
        self.start()

        # Connect click handler
        self.fig.canvas.mpl_connect("button_press_event", self.on_click)

    # -------------------- Game Setup --------------------
    def start(self) -> None:
        """Start or reset a game round."""
        self.ax.clear()

        # Reset game state
        self.doors, self.winner_index = self._init_monty_hall()
        self.prizes = ["CAR" if d == 1 else "GOAT" for d in self.doors]
        self.choice = None
        self.final_choice = None
        self.first_pick = True
        self.game_over = False
        self.illegal_move = False

        # Draw doors
        self._draw_doors([10, 10, 10], ["brown"]*3, ["black"]*3, [1]*3,
                         title="New game started, pick any door.")

    # -------------------- Click Handling --------------------
    def on_click(self, event):
        """Handle mouse clicks on the plot."""
        if event.inaxes != self.ax:
            return

        if self.game_over:
            # Restart game on click after game over
            self.start()
            return

        if self.first_pick:
            self._handle_first_pick(event.xdata)
        else:
            self._handle_second_pick(event.xdata)

        if not self.illegal_move:
            self._update_bar_chart()

    def _handle_first_pick(self, x_coord):
        self.choice = self._get_door_from_click(x_coord)

    def _handle_second_pick(self, x_coord):
        self.final_choice = self._get_door_from_click(x_coord)

        # Prevent picking the opened door
        if self.final_choice == self.opened_door:
            self.ax.set_title("You selected the opened door. This game doesn't count.")
            self.illegal_move = True
            self.game_over = True

    # -------------------- Visualization --------------------
    def _draw_doors(self, values, colors, edge_colors, linewidths, title=""):
        """Helper to draw the door bars."""
        door_numbers = ["Door 1", "Door 2", "Door 3"]
        self.ax.bar(door_numbers, values, color=colors, width=0.6,
                    edgecolor=edge_colors, linewidth=linewidths)
        self.ax.set_title(title)
        self.ax.set_ylim(0, 12)

    def _update_bar_chart(self):
        if self.first_pick:
            # Highlight chosen door
            values = [10, 10, 10]
            colors = ["brown"] * 3
            edge_colors = ["black"] * 3
            linewidths = [1, 1, 1]

            edge_colors[self.choice] = "red"
            linewidths[self.choice] = 5

            # Host opens a goat door
            self.opened_door = self._open_door()
            colors[self.opened_door] = "gray"

            # Show opened prize text
            self.ax.clear()
            self.ax.text(self.prize_coordinates[self.opened_door], 5,
                         self.prizes[self.opened_door])
            self._draw_doors(values, colors, edge_colors, linewidths,
                             title=f"You chose door {self.choice+1}, "
                                   f"host opened door {self.opened_door+1}.\n"
                                   "Decide your final door.")
            self.first_pick = False

        else:  # Final pick
            values = [10, 10, 10]
            colors = ["gray"] * 3
            colors[self.winner_index] = "green"

            edge_colors = ["black"] * 3
            linewidths = [1] * 3
            edge_colors[self.final_choice] = "red"
            linewidths[self.final_choice] = 5

            self.ax.clear()
            for i in range(3):
                self.ax.text(self.prize_coordinates[i], 5, self.prizes[i])
            self._draw_doors(values, colors, edge_colors, linewidths,
                             title=self._final_message())

            self.game_over = True
            self._update_stats()
            self._update_results_chart()

    # -------------------- Game Logic --------------------
    def _init_monty_hall(self):
        doors = np.array([0, 0, 0])
        winner_index = np.random.randint(0, 3)
        doors[winner_index] = 1
        return doors, winner_index

    def _open_door(self):
        openable_doors = [i for i in range(3) if i not in (self.winner_index, self.choice)]
        return np.random.choice(openable_doors)

    def _get_door_from_click(self, x_coord):
        """Map x coordinate to a door index."""
        if -0.3 <= x_coord <= 0.3:
            return 0
        elif 0.7 <= x_coord <= 1.3:
            return 1
        elif 1.7 <= x_coord <= 2.3:
            return 2
        return None

    def _final_message(self):
        switch = self.choice != self.final_choice
        result = self.prizes[self.final_choice]
        msg = "switched" if switch else "stayed"
        return f"You {msg} to door #{self.final_choice+1}\nYou got a {result}"

    # -------------------- Stats Tracking --------------------
    def _update_stats(self):
        self.games_finished += 1
        switched = self.choice != self.final_choice
        key = "switch" if switched else "stay"
        self.memory_wins[key] += self.doors[self.final_choice]
        self.memory_games[key] += 1

    def _update_results_chart(self):
        self.results_ax.clear()
        self.results_ax.set_title(
            f"Games finished: {self.games_finished}\n"
            f"Switches: {self.memory_games['switch']}, "
            f"Stays: {self.memory_games['stay']}"
        )

        # Safe division
        switch_rate = (self.memory_wins["switch"] / self.memory_games["switch"]
                       if self.memory_games["switch"] > 0 else 0)
        stay_rate = (self.memory_wins["stay"] / self.memory_games["stay"]
                     if self.memory_games["stay"] > 0 else 0)

        self.results_ax.scatter(["switch", "stay"], [switch_rate, stay_rate], s=350)
        self.results_ax.set_ylim(0, 1)
    


def success_rate_plot(f):
    def _plot(switch, n_iterations):
        wins = 0
        # iterations = 1000

        for _ in range(n_iterations):
                wins += f(switch=switch)

        win_rate = wins / n_iterations
        loss_rate = 1 - win_rate

        fig, ax = plt.subplots(1, 1, figsize=(10, 4))
        ax.pie(
            [win_rate, loss_rate],
            labels=["Win a car", "Win... a goat?"],
            colors=sns.color_palette("pastel")[2:],
            autopct="%.0f%%",
        )

        msg = "always" if switch else "never"
        ax.set_title(f"Win rate if you {msg} switch doors ({n_iterations} simulations)")
        plt.show()
        
    def _plot_generalized(switch, n_iterations, n = 3, k = 1):
        wins = 0
        # iterations = 1000

        for _ in range(n_iterations):
            try:
                wins += f(switch=switch, n = n, k = k)
            except ValueError:
                print("n is the number of doors and k is the amount of doors the host opens. Since you have already picked one door, k has to be at most n-2, so there is at least one openable door after the host open the k doors.")
                return

        win_rate = wins / n_iterations
        loss_rate = 1 - win_rate

        fig, ax = plt.subplots(1, 1, figsize=(12, 4))
        ax.pie(
            [win_rate, loss_rate],
            labels=["Win a car", "Win... a goat?"],
            colors=sns.color_palette("pastel")[2:],
            autopct="%.0f%%",
        )

        msg = "always" if switch else "never"
        ax.set_title(f"Win rate if you {msg} switch doors ({n_iterations} simulations)")
        plt.show()


    n_iterations_selection = widgets.SelectionSlider(
        options=[1, 10, 100, 1000],
        value=1,
        description="# iterations",
        disabled=False,
        continuous_update=False,
        orientation="horizontal",
        readout=True,
    )

    strategy_selection = widgets.RadioButtons(
        options=[True, False],
        value=False,
        description="Switch Doors?",
        disabled=False,
    )
    
    if f.__qualname__ == 'monty_hall':
        
        interact_manual(
        _plot, switch=strategy_selection, n_iterations=n_iterations_selection,
    )
        
    
        
    if f.__qualname__ == 'generalized_monty_hall':
        
        disabled = False

        n_selection = widgets.SelectionSlider(
        options=range(3,101),
        value=3,
        description="n",
        disabled=disabled,
    )
        
        
        k_selection = widgets.SelectionSlider(
        options=range(0,99),
        value=1,
        description="k",
        disabled=disabled,
    )
        
        interact_manual(
        _plot_generalized, switch=strategy_selection, n_iterations=n_iterations_selection, n = n_selection, k = k_selection
    )



df_anscombe = pd.read_csv('data/df_anscombe.csv')
df_datasaurus = pd.read_csv("data/datasaurus.csv")

def plot_anscombes_quartet():
    fig, axs = plt.subplots(2,2, figsize = (8,5), tight_layout = True)
    i = 1
    fig.suptitle("Anscombe's quartet", fontsize = 16)
    for line in axs:
        for ax in line:
            ax.scatter(df_anscombe[df_anscombe.group == i]['x'],df_anscombe[df_anscombe.group == i]['y'])
            ax.set_title(f'Group {i}')
            ax.set_ylim(2,15)
            ax.set_xlim(0,21)
            ax.set_xlabel('x')
            ax.set_ylabel('y')
            i+=1
        
def display_widget():

    dropdown_graph_1 = widgets.Dropdown(
    options=df_datasaurus.group.unique(),
    value='dino',
    description='Data set 1: ',
    disabled=False,
)
    
    statistics_graph_1 = widgets.Button(
    value=False,
    description='Compute stats',
    disabled=False,
    button_style='',
    tooltip='Description',
    icon='' 
)

    dropdown_graph_2 = widgets.Dropdown(
    options=df_datasaurus.group.unique(),
    value='h_lines',
    description='Data set 2: ',
    disabled=False,
)
    
    statistics_graph_2 = widgets.Button(
    value=False,
    description='Compute stats',
    disabled=False,
    button_style='',
    tooltip='Description',
    icon='' 
)
    plotted_stats_graph_1 = None
    plotted_stats_graph_2 = None

    fig = plt.figure(figsize = (8,4), tight_layout = True)
    gs = gridspec.GridSpec(2,2)
    ax_1 = fig.add_subplot(gs[0,0])
    ax_2 = fig.add_subplot(gs[1,0])
    ax_text_1 = fig.add_subplot(gs[0,1])
    ax_text_2 = fig.add_subplot(gs[1,1])
    df_group_1 = df_datasaurus.groupby('group').get_group('dino')
    df_group_2 = df_datasaurus.groupby('group').get_group('h_lines')
    sc_1 = ax_1.scatter(df_group_1['x'],df_group_1['y'], s = 4)
    sc_2 = ax_2.scatter(df_group_2['x'],df_group_2['y'], s = 4)
    ax_1.set_xlabel('x')
    ax_1.set_ylabel('y')
    ax_2.set_xlabel('x')
    ax_2.set_ylabel('y')
    ax_text_1.axis('off')
    ax_text_2.axis('off')
    
    def dropdown_choice(value, plotted_stats, ax_text, sc):
        if value.new != plotted_stats:
            ax_text.clear()
            ax_text.axis('off')
        sc.set_offsets(df_datasaurus.groupby('group').get_group(value.new)[['x', 'y']])
        fig.canvas.draw_idle()
    
        
    def get_stats(value, plotted_stats, ax_text, dropdown, val):
        value = dropdown.value
        if value == plotted_stats:
            return
        ax_text.clear()
        ax_text.axis('off')
        df_group = df_datasaurus.groupby('group').get_group(value)[['x','y']]
        means = df_group.mean()
        var = df_group.var()
        corr = df_group.corr()
        ax_text.text(0,
                    0,
                    f"Statistics:\n      Mean x:      {means['x']:.2f}\n      Variance x: {var['x']:.2f}\n\n      Mean y:      {means['y']:.2f}\n      Variance y: {var['y']:.2f}\n\n      Correlation:  {corr['x']['y']:.2f}"
                    )
        if val == 1:
            plotted_stats_graph_1 = value
        if val == 2:
            plotted_stats_graph_2 = value
        
        
        

    dropdown_graph_1.observe(lambda value: dropdown_choice(value,plotted_stats_graph_1, ax_text_1, sc_1), names = 'value')
    statistics_graph_1.on_click(lambda value: get_stats(value, plotted_stats_graph_1, ax_text_1, dropdown_graph_1,1))
    dropdown_graph_2.observe(lambda value: dropdown_choice(value,plotted_stats_graph_2, ax_text_2, sc_2), names = 'value')
    statistics_graph_2.on_click(lambda value: get_stats(value, plotted_stats_graph_2, ax_text_2, dropdown_graph_2,2))    
    graph_1_box = HBox([dropdown_graph_1, statistics_graph_1])
    graph_2_box = HBox([dropdown_graph_2, statistics_graph_2])
    display(VBox([graph_1_box,graph_2_box]))
    

def plot_datasaurus():

    fig, axs = plt.subplots(6,2, figsize = (7,9), tight_layout = True)
    i = 0
    fig.suptitle("Datasaurus", fontsize = 16)
    for line in axs:
        for ax in line:
            if i > 12:
                ax.axis('off')
            else:
                group = df_datasaurus.group.unique()[i]
                ax.scatter(df_datasaurus[df_datasaurus.group == group]['x'],df_datasaurus[df_datasaurus.group == group]['y'], s = 4)
                ax.set_title(f'Group {group}')
                ax.set_ylim(-5,110)
                ax.set_xlim(10,110)
                ax.set_xlabel('x')
                ax.set_ylabel('y')
                i+=1


def reset_answers():
    with open("answers.json", "w") as f:
        json.dump({}, f)

def exercise_example():
    mean = widgets.FloatText(
#         value='',
        placeholder=0.0,
        description='Probability:',
        disabled=False   
    )

    
    button = widgets.Button(description="Save your answer!", button_style="success")
    output = widgets.Output()
    
    display(mean)
    
    display(button, output)

    def on_button_clicked(b):
                    
        with output:
            print("Answer for the example exercise saved.")
            

    button.on_click(on_button_clicked)       
        
def exercise_1():
    mean = widgets.FloatText(
#         value='',
        placeholder=0.0,
        description='Mean:',
        disabled=False   
    )

    var = widgets.FloatText(
#         value='',
        placeholder=0.0,
        description='Variance:',
        disabled=False   
    )

    
    button = widgets.Button(description="Save your answer!", button_style="success")
    output = widgets.Output()
    
    display(mean)
    display(var)
#     display(cov)
    
    display(button, output)

    def on_button_clicked(b):
        
        with open("answers.json", "r") as f:
            source_dict = json.load(f)
            
        answer_dict = {
            "ex1": {
                "mean": mean.value,
                "var": var.value,
            }
        }
        
        source_dict.update(answer_dict)
        
        with open("answers.json", "w") as f:
            json.dump(source_dict, f)
            
        with output:
            print("Answer for exercise 1 saved.")
            

    button.on_click(on_button_clicked)

    
def exercise_2():
    hist = widgets.ToggleButtons(
        options=['left', 'center', 'right'],
        description='Your answer:',
        disabled=False,
        button_style='', # 'success', 'info', 'warning', 'danger' or ''
    )
    
    button = widgets.Button(description="Save your answer!", button_style="success")
    output = widgets.Output()
    
    display(hist)

    display(button, output)

    def on_button_clicked(b):
        
        with open("answers.json", "r") as f:
            source_dict = json.load(f)
            
        answer_dict = {
            "ex2": {
                "hist": hist.value
            }
        }
        
        source_dict.update(answer_dict)
        
        with open("answers.json", "w") as f:
            json.dump(source_dict, f)
            
        with output:
            print("Answer for exercise 2 saved.")
            

    button.on_click(on_button_clicked)
    
    
def exercise_3():
    sum_2_8 = widgets.FloatText(
#         value='',
        placeholder=0.0,
        description='P for sum=2',
        style = {'description_width': 'initial'},
        disabled=False   
    )

    sum_3_7 = widgets.FloatText(
#         value='',
        placeholder=0.0,
        description='P for sum=3:',
        style = {'description_width': 'initial'},
        disabled=False   
    )

    sum_4_6 = widgets.FloatText(
#         value='',
        placeholder=0.0,
        description='P for sum=4:',
        style = {'description_width': 'initial'},
        disabled=False   
    )
    
    sum_5 = widgets.FloatText(
#         value='',
        placeholder=0.0,
        description='P for sum=5:',
        style = {'description_width': 'initial'},
        disabled=False   
    )
    
    button = widgets.Button(description="Save your answer!", button_style="success")
    output = widgets.Output()
    
    display(sum_2_8)
    display(sum_3_7)
    display(sum_4_6)
    display(sum_5)
    
    display(button, output)

    def on_button_clicked(b):
        
        with open("answers.json", "r") as f:
            source_dict = json.load(f)
            
        answer_dict = {
            "ex3": {
                "sum_2_8": sum_2_8.value,
                "sum_3_7": sum_3_7.value,
                "sum_4_6": sum_4_6.value,
                "sum_5": sum_5.value
            }
        }
        
        source_dict.update(answer_dict)
        
        with open("answers.json", "w") as f:
            json.dump(source_dict, f)
            
        with output:
            print("Answer for exercise 3 saved.")
            

    button.on_click(on_button_clicked)

def exercise_4():
    mean = widgets.FloatText(
#         value='',
        placeholder=0.0,
        description='Mean:',
        disabled=False   
    )

    var = widgets.FloatText(
#         value='',
        placeholder=0.0,
        description='Variance:',
        disabled=False   
    )

    cov = widgets.FloatText(
#         value='',
        placeholder=0.0,
        description='Covariance:',
        disabled=False   
    )
    
    button = widgets.Button(description="Save your answer!", button_style="success")
    output = widgets.Output()
    
    display(mean)
    display(var)
    display(cov)
    
    display(button, output)

    def on_button_clicked(b):
        
        with open("answers.json", "r") as f:
            source_dict = json.load(f)
            
        answer_dict = {
            "ex4": {
                "mean": mean.value,
                "var": var.value,
                "cov": cov.value
            }
        }
        
        source_dict.update(answer_dict)
        
        with open("answers.json", "w") as f:
            json.dump(source_dict, f)
            
        with output:
            print("Answer for exercise 4 saved.")
            

    button.on_click(on_button_clicked)

    
def exercise_5():
    hist = widgets.ToggleButtons(
        options=['left', 'center', 'right'],
        description='Your answer:',
        disabled=False,
        button_style='', # 'success', 'info', 'warning', 'danger' or ''
    )
    
    button = widgets.Button(description="Save your answer!", button_style="success")
    output = widgets.Output()
    
    display(hist)

    display(button, output)

    def on_button_clicked(b):
        
        with open("answers.json", "r") as f:
            source_dict = json.load(f)
            
        answer_dict = {
            "ex5": {
                "hist": hist.value
            }
        }
        
        source_dict.update(answer_dict)
        
        with open("answers.json", "w") as f:
            json.dump(source_dict, f)
            
        with output:
            print("Answer for exercise 5 saved.")
            

    button.on_click(on_button_clicked)
    

def exercise_6():
    max_sum = widgets.IntSlider(
        value=2,
        min=2,
        max=12,
        step=1,
        description='Sum:',
        disabled=False,
        continuous_update=False,
        orientation='horizontal',
        readout=True,
        readout_format='d'
    )
    
    button = widgets.Button(description="Save your answer!", button_style="success")
    output = widgets.Output()
    
    display(max_sum)

    display(button, output)

    def on_button_clicked(b):
        
        with open("answers.json", "r") as f:
            source_dict = json.load(f)
            
        answer_dict = {
            "ex6": {
                "max_sum": max_sum.value
            }
        }
        
        source_dict.update(answer_dict)
        
        with open("answers.json", "w") as f:
            json.dump(source_dict, f)
            
        with output:
            print("Answer for exercise 6 saved.")
            

    button.on_click(on_button_clicked)
    
    
def exercise_7():
    hist = widgets.ToggleButtons(
        options=['left-most', 'left-center', 'right-center', 'right-most'],
        description='Your answer:',
        disabled=False,
        button_style='', # 'success', 'info', 'warning', 'danger' or ''
    )
    
    button = widgets.Button(description="Save your answer!", button_style="success")
    output = widgets.Output()
    
    display(hist)

    display(button, output)

    def on_button_clicked(b):
        
        with open("answers.json", "r") as f:
            source_dict = json.load(f)
            
        answer_dict = {
            "ex7": {
                "hist": hist.value
            }
        }
        
        source_dict.update(answer_dict)
        
        with open("answers.json", "w") as f:
            json.dump(source_dict, f)
            
        with output:
            print("Answer for exercise 7 saved.")
            

    button.on_click(on_button_clicked)
    
    
def exercise_8():
    hist = widgets.ToggleButtons(
        options=['left-most', 'left-center', 'right-center', 'right-most'],
        description='Your answer:',
        disabled=False,
        button_style='', # 'success', 'info', 'warning', 'danger' or ''
    )
    
    button = widgets.Button(description="Save your answer!", button_style="success")
    output = widgets.Output()
    
    display(hist)

    display(button, output)

    def on_button_clicked(b):
        
        with open("answers.json", "r") as f:
            source_dict = json.load(f)
            
        answer_dict = {
            "ex8": {
                "hist": hist.value
            }
        }
        
        source_dict.update(answer_dict)
        
        with open("answers.json", "w") as f:
            json.dump(source_dict, f)
            
        with output:
            print("Answer for exercise 8 saved.")
            

    button.on_click(on_button_clicked)
    
    
def exercise_9():
    mean = widgets.ToggleButtons(
        options=['stays the same', 'increases', 'decreases'],
        description='The mean of the sum:',
        disabled=False,
        button_style='',
    )
    
    var = widgets.ToggleButtons(
        options=['stays the same', 'increases', 'decreases'],
        description='The variance of the sum:',
        disabled=False,
        button_style='',
    )
    
    cov = widgets.ToggleButtons(
        options=['stays the same', 'increases', 'decreases'],
        description='The covariance of the joint distribution:',
        disabled=False,
        button_style='',
    )
    
    button = widgets.Button(description="Save your answer!", button_style="success")
    output = widgets.Output()
    
    print("As the number of sides in the die increases:")
    display(mean)
    display(var)
    display(cov)

    display(button, output)

    def on_button_clicked(b):
        
        with open("answers.json", "r") as f:
            source_dict = json.load(f)
            
        answer_dict = {
            "ex9": {
                "mean": mean.value,
                "var": var.value,
                "cov": cov.value,
            }
        }
        
        source_dict.update(answer_dict)
        
        with open("answers.json", "w") as f:
            json.dump(source_dict, f)
            
        with output:
            print("Answer for exercise 9 saved.")
            

    button.on_click(on_button_clicked)
    
    

def exercise_10():
    options = widgets.RadioButtons(
                options=[
                    'the mean and variance is the same regardless of which side is loaded', 
                    'having the sides 3 or 4 loaded will yield a higher covariance than any other sides', 
                    'the mean will decrease as the value of the loaded side increases', 
                    'changing the loaded side from 1 to 6 will yield a higher mean but the same variance'
                ],
                layout={'width': 'max-content'}
            )
    
    button = widgets.Button(description="Save your answer!", button_style="success")
    output = widgets.Output()
    
    display(options)

    display(button, output)

    def on_button_clicked(b):
        
        with open("answers.json", "r") as f:
            source_dict = json.load(f)
            
        answer_dict = {
            "ex10": {
                "options": options.value,
            }
        }
        
        source_dict.update(answer_dict)
        
        with open("answers.json", "w") as f:
            json.dump(source_dict, f)
            
        with output:
            print("Answer for exercise 10 saved.")
            

    button.on_click(on_button_clicked)
    
    
def exercise_11():
    options = widgets.RadioButtons(
                options=[
                    'yes, but only if one of the sides is loaded', 
                    'no, regardless if the die is fair or not', 
                    'yes, but only if the die is fair', 
                    'yes, regardless if the die is fair or not'
                ],
                layout={'width': 'max-content'}
            )
    
    button = widgets.Button(description="Save your answer!", button_style="success")
    output = widgets.Output()
    
    display(options)

    display(button, output)

    def on_button_clicked(b):
        
        with open("answers.json", "r") as f:
            source_dict = json.load(f)
            
        answer_dict = {
            "ex11": {
                "options": options.value,
            }
        }
        
        source_dict.update(answer_dict)
        
        with open("answers.json", "w") as f:
            json.dump(source_dict, f)
            
        with output:
            print("Answer for exercise 11 saved.")
            

    button.on_click(on_button_clicked)
    
    
def check_submissions():
    with open("./answers.json", "r") as f:
        answer_dict = json.load(f)
        
    saved_exercises = [k for k in answer_dict.keys()]
    expected = ['ex1', 'ex2', 'ex3', 'ex4', 'ex5', 'ex6', 'ex7', 'ex8', 'ex9', 'ex10', 'ex11']
    missing = [e for e in expected if not e in saved_exercises]
    
    if missing:
        print(f"missing answers for exercises {[ex.split('ex')[1] for ex in missing]}\n\nSave your answers before submitting for grading!")
        return
    
    print("All answers saved, you can submit the assignment for grading!")



def sample_means(data, sample_size):
    means = []

    for _ in range(10_000):
        sample = np.random.choice(data, size=sample_size)
        means.append(np.mean(sample))

    return np.array(means)


def gaussian_clt():
    def _plot(mu, sigma, sample_size):
        #         mu = 10
        #         sigma = 5

        gaussian_population = np.random.normal(mu, sigma, 100_000)
        gaussiam_sample_means = sample_means(gaussian_population, sample_size)
        x_range = np.linspace(
            min(gaussiam_sample_means), max(gaussiam_sample_means), 100
        )

        sample_means_mean = np.mean(gaussiam_sample_means)
        sample_means_std = np.std(gaussiam_sample_means)
        clt_std = sigma / np.sqrt(sample_size)

        estimated_pop_sigma = sample_means_std * np.sqrt(sample_size)

        std_err = abs(clt_std - sample_means_std) / clt_std

        clt_holds = True if std_err < 0.1 else False

        #         print(f"Mean of sample means: {sample_means_mean:.2f}\n")
        #         print(f"Std of sample means: {sample_means_std:.2f}\n")
        #         print(f"Theoretical sigma: {clt_std:.2f}\n")
        #         print(f"Estimated population sigma: {estimated_pop_sigma:.2f}\n")

        #         print(f"Error: {std_err:.2f}\n")
        #         print(f"CLT holds?: {clt_holds}\n")

        mu2 = mu
        sigma2 = sigma / np.sqrt(sample_size)
        #         fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(10, 6))
        fig, axes = plt.subplot_mosaic(
            [["top row", "top row"], ["bottom left", "bottom right"]], figsize=(10, 5)
        )

        ax1 = axes["top row"]
        ax2 = axes["bottom left"]
        ax3 = axes["bottom right"]
        sns.histplot(gaussian_population, stat="density", ax=ax1)
        ax1.set_title("Population Distribution")
        ax2.set_title("Sample Means Distribution")
        ax3.set_title("QQ Plot of Sample Means")

        sns.histplot(gaussiam_sample_means, stat="density", ax=ax2, label="hist")
        sns.kdeplot(
            data=gaussiam_sample_means,
            color="crimson",
            ax=ax2,
            label="kde",
            linestyle="dashed",
            fill=True,
        )
        ax2.plot(
            x_range,
            norm.pdf(x_range, loc=mu2, scale=sigma2),
            color="black",
            label="gaussian",
            linestyle="solid",
        )
        ax2.legend()

        stats.probplot(gaussiam_sample_means, plot=ax3, fit=True)
        plt.tight_layout()
        plt.show()

    mu_selection = widgets.FloatSlider(
        value=10.0,
        min=0.01,
        max=50.0,
        step=1.0,
        description="mu",
        disabled=False,
        continuous_update=False,
        orientation="horizontal",
        readout=True,
        readout_format=".1f",
    )

    sigma_selection = widgets.FloatSlider(
        value=5.0,
        min=0.01,
        max=20.0,
        step=0.1,
        description="sigma",
        disabled=False,
        continuous_update=False,
        orientation="horizontal",
        readout=True,
        readout_format=".1f",
    )

    sample_size_selection = widgets.IntSlider(
        value=2,
        min=2,
        max=100,
        step=1,
        description="sample_size",
        disabled=False,
        continuous_update=False,
        orientation="horizontal",
        readout=True,
        readout_format="d",
    )

    interact_manual(
        _plot, sample_size=sample_size_selection, mu=mu_selection, sigma=sigma_selection
    )


def binomial_clt():
    def _plot(n, p, sample_size):
        mu = n * p
        sigma = np.sqrt(n * p * (1 - p)) / np.sqrt(sample_size)
        N = n * sample_size
#         sigma = np.sqrt(n * p * (1 - p)) / np.sqrt(N)

        binomial_population = np.random.binomial(n, p, 100_000)

        binomial_sample_means = sample_means(binomial_population, sample_size)

        x_range = np.linspace(
            min(binomial_sample_means), max(binomial_sample_means), 100
        )

        condition_val = np.min([N * p, N * (1 - p)])

        condition = True if condition_val >= 5 else False

        sample_means_mean = np.mean(binomial_sample_means)
        sample_means_std = np.std(binomial_sample_means)
        clt_std = np.std(binomial_population) / np.sqrt(sample_size)

        estimated_pop_sigma = sample_means_std * np.sqrt(sample_size)

        std_err = abs(clt_std - sample_means_std) / clt_std

        clt_holds = True if std_err < 0.1 else False

        #         print(f"Value of N: {N}\n")
        print(f"Condition value: {condition_val:.1f}")

        #         fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
        fig, axes = plt.subplot_mosaic(
            [["top row", "top row"], ["bottom left", "bottom right"]], figsize=(10, 5)
        )

        ax1 = axes["top row"]
        ax2 = axes["bottom left"]
        ax3 = axes["bottom right"]
        ax1.set_title("Population Distribution")
        ax2.set_title("Sample Means Distribution")
        ax3.set_title("QQ Plot of Sample Means")
        sns.histplot(binomial_population, stat="density", ax=ax1)

        sns.histplot(binomial_sample_means, stat="density", ax=ax2, label="hist")
        sns.kdeplot(
            data=binomial_sample_means,
            color="crimson",
            ax=ax2,
            label="kde",
            linestyle="dashed",
            fill=True,
        )
        ax2.plot(
            x_range,
            norm.pdf(x_range, loc=mu, scale=sigma),
            color="black",
            label="gaussian",
            linestyle="solid",
        )
        ax2.legend()
        stats.probplot(binomial_sample_means, plot=ax3, fit=True)
        plt.tight_layout()
        plt.show()

    #         print(f"Condition holds?: {condition} with value of {condition_val:.2f}\n")

    #         print(f"Mean of sample means: {sample_means_mean:.2f}\n")
    #         print(f"Std of sample means: {sample_means_std:.2f}\n")
    #         print(f"Theoretical sigma: {clt_std:.2f}\n")
    #         print(f"Estimated population sigma: {estimated_pop_sigma:.2f}\n")

    sample_size_selection = widgets.IntSlider(
        value=2,
        min=2,
        max=50,
        step=1,
        description="sample_size",
        disabled=False,
        continuous_update=False,
        orientation="horizontal",
        readout=True,
        readout_format="d",
    )

    n_selection = widgets.IntSlider(
        value=2,
        min=2,
        max=50,
        step=1,
        description="n",
        disabled=False,
        continuous_update=False,
        orientation="horizontal",
        readout=True,
        readout_format="d",
    )

    prob_success_selection = widgets.FloatSlider(
        value=0.5,
        min=0.01,
        max=0.99,
        step=0.1,
        description="p",
        disabled=False,
        continuous_update=False,
        orientation="horizontal",
        readout=True,
        readout_format=".1f",
    )

    interact_manual(
        _plot,
        sample_size=sample_size_selection,
        p=prob_success_selection,
        n=n_selection,
    )


def poisson_clt():
    def _plot(mu, sample_size):
        sigma = np.sqrt(mu) / np.sqrt(sample_size)

        poisson_population = np.random.poisson(mu, 100_000)

        poisson_sample_means = sample_means(poisson_population, sample_size)

        x_range = np.linspace(min(poisson_sample_means), max(poisson_sample_means), 100)

        fig, axes = plt.subplot_mosaic(
            [["top row", "top row"], ["bottom left", "bottom right"]], figsize=(10, 5)
        )

        ax1 = axes["top row"]
        ax2 = axes["bottom left"]
        ax3 = axes["bottom right"]
        ax1.set_title("Population Distribution")
        ax2.set_title("Sample Means Distribution")
        ax3.set_title("QQ Plot of Sample Means")
        sns.histplot(poisson_population, stat="density", ax=ax1)

        sns.histplot(poisson_sample_means, stat="density", ax=ax2, label="hist")
        sns.kdeplot(
            data=poisson_sample_means,
            color="crimson",
            ax=ax2,
            label="kde",
            linestyle="dashed",
            fill=True,
        )
        ax2.plot(
            x_range,
            norm.pdf(x_range, loc=mu, scale=sigma),
            color="black",
            label="gaussian",
            linestyle="solid",
        )
        ax2.legend()
        stats.probplot(poisson_sample_means, plot=ax3, fit=True)
        plt.tight_layout()
        plt.show()

    sample_size_selection = widgets.IntSlider(
        value=2,
        min=2,
        max=50,
        step=1,
        description="sample_size",
        disabled=False,
        continuous_update=False,
        orientation="horizontal",
        readout=True,
        readout_format="d",
    )

    mu_selection = widgets.FloatSlider(
        value=1.5,
        min=0.01,
        max=5.0,
        #         step=1.0,
        description="mu",
        disabled=False,
        continuous_update=False,
        orientation="horizontal",
        readout=True,
        readout_format=".1f",
    )

    interact_manual(_plot, sample_size=sample_size_selection, mu=mu_selection)


def plot_kde_and_qq(sample_means_data, mu_sample_means, sigma_sample_means):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

    # Define the x-range for the Gaussian curve (this is just for plotting purposes)
    x_range = np.linspace(min(sample_means_data), max(sample_means_data), 100)

    # Histogram of sample means (blue)
    sns.histplot(sample_means_data, stat="density", label="hist", ax=ax1)

    # Estimated PDF of sample means (red)
    sns.kdeplot(
        data=sample_means_data,
        color="crimson",
        label="kde",
        linestyle="dashed",
        fill=True,
        ax=ax1,
    )

    # Gaussian curve with estimated mu and sigma (black)
    ax1.plot(
        x_range,
        norm.pdf(x_range, loc=mu_sample_means, scale=sigma_sample_means),
        color="black",
        label="gaussian",
    )

    res = stats.probplot(sample_means_data, plot=ax2, fit=True)

    ax1.legend()
    plt.show()


FONT_SIZE_TICKS = 14
FONT_SIZE_TITLE = 20
FONT_SIZE_AXES = 16


def calculate_feature_importance(features, lr, X_test, y_test):
    if len(features) > 1:
        bunch = permutation_importance(
            lr, X_test, y_test, n_repeats=10, random_state=42
        )
        imp_means = bunch.importances_mean
        ordered_imp_means_args = np.argsort(imp_means)[::-1]

        results = {}
        for i in ordered_imp_means_args:
            name = list(X_test.columns)[i]
            imp_score = imp_means[i]
            results.update({name: [imp_score]})

        most_important = list(X_test.columns)[ordered_imp_means_args[0]]
        results_df = pd.DataFrame.from_dict(results)

        return most_important, results_df
    
    else:
        return features[0], None


def plot_feature_importance(df):
    # Create a plot for feature importance
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.set_xlabel("Importance Score", fontsize=FONT_SIZE_AXES)
    ax.set_ylabel("Feature", fontsize=FONT_SIZE_AXES)
    ax.set_title("Feature Importance", fontsize=FONT_SIZE_TITLE)
    ax.tick_params(labelsize=FONT_SIZE_TICKS)

    sns.barplot(data=df, orient="h", ax=ax, color="deepskyblue")

    plt.show()

    
def plot_happiness(variable, x1, y1, x2, y2):
    """Plots a predictor variable on x-axis and happiness (life ladder) on y axis.

    Args:
        variable: The name of the x axis variable
        x1, y1: The x, y original data to be plotted. Both can be None if not available.
        x2, y2: The x, y data model to be plotted. Both can be None if not available.
    """
    # Create the plot
    fig, ax = plt.subplots(figsize=(8, 6))
    # Plot the original data
    ax.scatter(
        x1, y1, color="blue", edgecolors="white", s=15, label="Training Data"
    )
    # Plot the model
    ax.scatter(
        x2, y2,
        color="orange", edgecolors="black", s=15, marker="D", label="Predictions on the Test Set"
    )
    
    variable_title = " ".join(variable.split("_")).title()
    ax.set_xlabel(f"{variable_title}", fontsize=FONT_SIZE_AXES)
    ax.set_ylabel("Life Lsadder (1-10)", fontsize=FONT_SIZE_AXES)
    ax.set_title(f"Happiness vs. {variable_title}", fontsize=FONT_SIZE_TITLE)
    ax.tick_params(labelsize=FONT_SIZE_TICKS)
    ax.legend(fontsize=FONT_SIZE_TICKS)
