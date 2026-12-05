import disk, logs, json
from datetime import datetime

def Handle_report_command(args, caller, config):
    diskReport = disk.Handle_disk_command(args, __name__, config["disk"])
    logReport = logs.Handle_logs_command(args, __name__, config["log"])

    disks = diskReport
    log = logReport
    report = {}
    report["date"] = str(datetime.now())
    report["disks"] = disks
    report["logs"] = log
    report = json.dumps(report)
    if caller == "__main__":
        try:
            with open(f"{args.out}", 'w') as file:
                json.dump(report, file, indent=4)
        except Exception as e:
            print(e)
            print("An error has occured, couldn't create the report file")
        else:
            print("Your report file was created successfully")
    return
        