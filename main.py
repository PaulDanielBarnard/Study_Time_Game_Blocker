import psutil
import time
import tkinter as tk
from tkinter import messagebox
import subprocess # For optional restarting

def show_warning():
    """Show warning popup when game is blocked"""
    root = tk.Tk()
    root.withdraw()  # Hide the main window
    messagebox.showwarning(
        "Study Time",
        "Gaming is currently blocked.\nFocus on your studies, Dickhead!"
    )
    root.destroy()

def stop_games(game_process_names):
    """Stops specified game processes and shows warning."""
    print("Monitoring for game processes...")
    for proc in psutil.process_iter(['name']):
        if proc.info['name'] in game_process_names:
            print(f"Blocking {proc.info['name']} (PID: {proc.pid})")
            try:
                show_warning()
                proc.terminate()
            except psutil.NoSuchProcess:
                pass # Process already terminated

def main():
    game_processes = [
        "steam.exe",
        "EpicGamesLauncher.exe",
        "GalaxyClient.exe", # GOG Galaxy
        "Origin.exe",
        "UbisoftConnect.exe",
        "RiotClientServices.exe",
        "BattleNet.exe",        "Xbox.exe",
        "EADesktop.exe",
        # Add common game executables
        "League of Legends.exe",
        "Valorant.exe",
        "CSGO.exe",
        "Fortnite.exe",
        "GTA5.exe",
        "Minecraft.exe",
        "RocketLeague.exe",
        "Terraria.exe",
        "CivilizationV.exe"
    ]
    
    print("Study protection active - Game blocking enabled")
    print("Press Ctrl+C to stop")
    
    try:
        while True:
            stop_games(game_processes)
            time.sleep(2)  # Check every 2 seconds
    except KeyboardInterrupt:
        print("\nStudy protection disabled")
        return

if __name__ == "__main__":
    main()