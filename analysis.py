import fastf1
import fastf1.plotting
import pandas as pd
import matplotlib.pyplot as plt

print("Setting up FastF1...")
fastf1.Cache.enable_cache('cache')
# Setup basic plotting styles for fastf1
fastf1.plotting.setup_mpl(mpl_timedelta_support=False, misc_mpl_mods=False, color_scheme='fastf1')

print("\n=== CHART 1: QUALIFYING SPEED TRACE ===")
print("Loading Monaco GP 2024 Qualifying session...")
session_q = fastf1.get_session(2024, 'Monaco', 'Q')
session_q.load()

print("Extracting fastest laps for LEC and VER...")
lec_fastest = session_q.laps.pick_driver('LEC').pick_fastest()
ver_fastest = session_q.laps.pick_driver('VER').pick_fastest()

print("Getting telemetry data...")
lec_car_data = lec_fastest.get_car_data().add_distance()
ver_car_data = ver_fastest.get_car_data().add_distance()

print("Plotting speed trace...")
plt.figure(figsize=(12, 6))
plt.plot(lec_car_data['Distance'], lec_car_data['Speed'], color='#E8002D', label='LEC')
plt.plot(ver_car_data['Distance'], ver_car_data['Speed'], color='#3671C6', label='VER')
plt.title("Monaco GP 2024 Qualifying — Speed Trace: LEC vs VER")
plt.xlabel("Distance (m)")
plt.ylabel("Speed (km/h)")
plt.legend()
plt.grid(True)
plt.savefig("speed_comparison.png", dpi=150)
plt.close()
print("Saved speed_comparison.png successfully.")

print("\n=== CHART 2: RACE LAP TIME PROGRESSION ===")
print("Loading Monaco GP 2024 Race session...")
session_r = fastf1.get_session(2024, 'Monaco', 'R')
session_r.load()

print("Extracting lap times for LEC, VER, SAI...")
drivers_c2 = {'LEC': '#E8002D', 'VER': '#3671C6', 'SAI': '#FF8000'}
plt.figure(figsize=(12, 6))

for drv, color in drivers_c2.items():
    laps = session_r.laps.pick_driver(drv).pick_quicklaps().dropna(subset=['LapTime'])
    # Convert timedelta to seconds
    lap_times_seconds = laps['LapTime'].dt.total_seconds()
    plt.plot(laps['LapNumber'], lap_times_seconds, color=color, label=drv, marker='o', markersize=4)

plt.title("Monaco GP 2024 Race — Lap Time Progression")
plt.xlabel("Lap Number")
plt.ylabel("Lap Time (seconds)")
plt.legend()
plt.grid(True)
plt.savefig("lap_times.png", dpi=150)
plt.close()
print("Saved lap_times.png successfully.")

print("\n=== CHART 3: TYRE STRATEGY VISUALISATION ===")
print("Getting tyre stint data for top 5 finishers...")
top_5_drivers = session_r.results['Abbreviation'].head(5).tolist()

tyre_colors = {
    'SOFT': 'red',
    'MEDIUM': 'yellow',
    'HARD': 'lightgrey',
    'INTERMEDIATE': 'green',
    'WET': 'blue'
}

plt.figure(figsize=(10, 6))
for i, drv in enumerate(top_5_drivers):
    driver_laps = session_r.laps.pick_driver(drv)
    stints = driver_laps[['Stint', 'Compound', 'LapNumber']].groupby(['Stint', 'Compound'])
    
    for (stint, compound), group in stints:
        start_lap = group['LapNumber'].min()
        end_lap = group['LapNumber'].max()
        
        plt.barh(y=drv, width=end_lap - start_lap + 1, left=start_lap - 0.5, 
                 color=tyre_colors.get(compound, 'grey'), edgecolor='black')

plt.gca().invert_yaxis() # Top finisher at the top
plt.title("Monaco GP 2024 — Tyre Strategy")
plt.xlabel("Lap Number")
plt.ylabel("Driver")
plt.grid(axis='x')
plt.savefig("tyre_strategy.png", dpi=150)
plt.close()
print("Saved tyre_strategy.png successfully.")

print("\n=== FINAL SUMMARY ===")
print("All 3 charts saved successfully:")
print(" - speed_comparison.png")
print(" - lap_times.png")
print(" - tyre_strategy.png")
print("Upload these to your GitHub repo and send the Mahindra Racing email.")
