import subprocess, shutil 

def usage_is_above_threshold(usage, threshold):
    if int(usage.strip("%")) > threshold:
        return True
    return False
    
def view_disks(result, args):
    for i, disk in enumerate(result):
        print("========================================================")
        message = (
            f"Disk Usage for: {disk["path"]}\n"
            f"Total: {disk["size"]}\n"
            f"Used: {disk["used"]}\n"
            f"Free: {disk["free"]}"
        )    
        print(message)
        if usage_is_above_threshold(disk["usage"], args.threshold):
            print(f"WARNING: usage is above {args.threshold}%")
        if i == len(result) - 1:
            print("========================================================")


def create_report(result, diskconfig):
    reportlist = []
    threshold = diskconfig["threshold"]

    for disk in result:

        Warning = usage_is_above_threshold(disk["usage"], threshold)
        diskreport = {
            "path": disk["path"],
            "used_percent": disk["usage"],
            "warning": Warning
        }
        reportlist.append(diskreport)
    return reportlist


def Handle_disk_command(args, caller, diskconfig):
    result = []
    for path in args.path:

        # for each path provided search for its info
        output = subprocess.run(f"df -h | grep '^{path}'", shell=True, capture_output=True, text=True).stdout
        output = output.split()
        
        # store each disk in a dict and append them to the list
        if output:
            disk = { 
                "path": path,
                "size": output[1],
                "used": output[2],
                "free": output[3],
                "usage": output[4],
                "mount": output[5]
            }
            result.append(disk)
        else:
            print("Disk doesn't exist")
    if caller == "__main__":
        view_disks(result, args)
    elif caller == "report":
        return create_report(result, diskconfig)
    return

