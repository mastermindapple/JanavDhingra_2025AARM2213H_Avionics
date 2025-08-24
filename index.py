import pandas
import matplotlib.animation as animation
from matplotlib import pyplot as plt
import seaborn as sns

df = pandas.read_csv('data.csv')



# Smooth altitudes using rolling mean (window=5 seconds)

#graph formatting
sns.set_style("darkgrid")
plt.rcParams["figure.figsize"] = (10,6)
plt.rcParams["axes.facecolor"] = "#0d1117"
plt.rcParams["figure.facecolor"] = "#0d1117"
plt.rcParams["axes.edgecolor"] = "white"
plt.rcParams["axes.labelcolor"] = "white"
plt.rcParams["xtick.color"] = "white"
plt.rcParams["ytick.color"] = "white"
plt.rcParams["text.color"] = "white"

fig, ax = plt.subplots()
line, = ax.plot([], [], lw=2, color="cyan", label="Altitude")
dot, = ax.plot([], [], 'o', color="red", markersize=8)  # rocket dot


#print(df.columns)
#print(df.head())



values = df['Pressure (Pa)'].values

y_values = []

for i in values:
    y_values.append(i)


T0 = 288.15      # K (standard temperature at sea level)
L = 0.0065       # K/m (temperature lapse rate)
R = 8.314        # J/(mol·K) (universal gas constant)
g = 9.80665      # m/s^2 (gravity)
M = 0.0289644    # kg/mol (molar mass of air)

P0 = y_values[0] # reference pressure (assumed at launch = sea level)
#formatting altitudes from pressure using some formula I found on the internet
altitudes = [(T0/L) * (1 - (p/P0)**((R*L)/(g*M))) for p in y_values]

print(altitudes)
#print(values)
smoothed_altitudes = pandas.Series(altitudes).rolling(window=5, center=True).mean().fillna(method="bfill").fillna(method="ffill")



x_values = []

#making a time array to plot on x axis

for i in range(1,len(values)+1):
    x_values.append(i)


#some more formatting(both graph styling, and data smoothing)
ax.set_xlim(0, max(x_values))
ax.set_ylim(0, max(altitudes)*1.1)
ax.set_xlabel("Time (s)", fontsize=12)
ax.set_ylabel("Altitude (m)", fontsize=12)
ax.set_title("🚀 Rocket Altitude vs Time", fontsize=14)
ax.legend(facecolor="#0d1117", edgecolor="white")

def init():
    line.set_data([], [])
    dot.set_data([], [])
    return line, dot

#animating by copy pasting code from internet
def animate(i):
    x = x_values[:i]
    y = altitudes[:i]
    line.set_data(x, y)
    if i > 0:
        dot.set_data(x[-1], y[-1])  # rocket tip
    return line, dot

ani = animation.FuncAnimation(fig, animate, init_func=init,
                              frames=len(x_values), interval=100, blit=True)

apogee_time = x_values[altitudes.index(max(altitudes))]
apogee_alt = max(altitudes)

ax.plot(apogee_time, apogee_alt, "yo", markersize=10, label="Apogee")
ax.annotate(f"Apogee\n{apogee_alt:.1f} m",
            xy=(apogee_time, apogee_alt),
            xytext=(apogee_time+5, apogee_alt+50),
            arrowprops=dict(facecolor='yellow', shrink=0.05),
            fontsize=10, color="yellow")




#final plotting
plt.plot(x_values, smoothed_altitudes)

plt.xlabel("Time (s)")
plt.ylabel("Altitude (m)")
plt.title("Rocket Altitude vs Time")
plt.grid(True)
plt.show()



