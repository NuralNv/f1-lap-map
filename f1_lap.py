import fastf1
import matplotlib.pyplot as plt
year = 2025
circuit = "Monza"
session_type = "Q"
driver = "VER"
session = fastf1.get_session(year, circuit, session_type)
session.load()
laps = session.laps
driver_laps = laps.pick_driver(driver)
fastest = driver_laps.pick_fastest()
telemetry = fastest.get_telemetry()
print(telemetry)
print(telemetry.columns)
print(telemetry["Speed"])
print(telemetry["Brake"])
print(telemetry["X"])
print(telemetry["Y"])
print(telemetry["Z"])
braking = telemetry[telemetry["Brake"] == True]
threshold = telemetry["Speed"].quantile(0.8)
fast = telemetry[telemetry["Speed"] > threshold]
print(threshold)
sc = plt.scatter(telemetry["X"], telemetry["Y"], c=telemetry["Speed"], cmap="turbo")
plt.scatter(braking["X"] , braking["Y"], color="violet", s=10)
plt.scatter(fast["X"], fast["Y"], color="black", s=10)
plt.colorbar(sc, label="Speed (km/h)")
names = {"Q": "Qualifying", "S": "Sprint", "R": "Race"}
plt.title(f"{driver} , {circuit} , {year} {names[session_type]}")
plt.axis("equal")
plt.xlabel("X Position")
plt.ylabel("Y Position")
plt.legend()
plt.savefig("monza_ver_qualifying.png", dpi=200)
plt.show() 