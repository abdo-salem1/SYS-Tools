import disk, logs, json
from datetime import datetime

def Handle_report_command(args, caller):
    diskReport = disk.Handle_disk_command(args, __name__)
    logReport = logs.Handle_logs_command(args, __name__)

    disks = diskReport
    log = logReport
    report = {}
    report["date"] = str(datetime.now())
    report["disks"] = disks
    report["logs"] = log
    report = json.dumps(report)
    print(report)
    if caller == "__main__":
        with open(f"{args.out}", 'w') as file:
            json.dump(report, file, indent=4)
    return
        