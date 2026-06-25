##Each LANDIS run is a separate folder with basic input files
##Script runs through each of these folders to run the RunScenario_BatchFile.bat file.
##https://realpython.com/python-subprocess/
##Several instants of this script can be run for parallel execution of several LANDIS scenario runs. 

import subprocess
import os

for folder in sorted(os.listdir(r"D:\400Batch\ema_runs")):
    subprocess.run(["cmd", "/c", "RunScenario_BatchFile.bat"], cwd=r"D:\400Batch\ema_runs" + "\\" + folder)
    print("Finish")
