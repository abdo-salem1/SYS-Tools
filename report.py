import disk, logs, json
from datetime import datetime

def Handle_report_command(args, caller, config):
    if not args.out.endswith(".json"):
        print("couldn't create the report make sure the report name ends with '.json'")
        return
    
    diskReport = disk.Handle_disk_command(args, __name__, config["disk"])
    logReport = logs.Handle_logs_command(args, __name__, config["log"])

    report = {}
    report["date"] = str(datetime.now())
    report["disks"] = diskReport
    report["logs"] = logReport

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
        