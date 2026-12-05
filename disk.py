import subprocess, shutil 

def usage_is_above_threshold(usage, threshold):
    if usage > threshold:
        return True
    return False
    
def view_disks(result, args):
    for i, disk in enumerate(result):
        print("========================================================")
        message = (
            f"Disk Usage for: {disk["path"]}\n"
            f"Total: {disk["size"]} GB\n"
            f"Used: {disk["used"]} GB\n"
            f"Free: {disk["free"]} GB"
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

        warning = usage_is_above_threshold(disk["usage"], threshold)
        diskreport = {
            "path": disk["path"],
            "used_percent": f"{disk["usage"]}%",
            "warning": warning
        }
        reportlist.append(diskreport)
    return reportlist


def Handle_disk_command(args, caller, diskconfig):
    result = []
    for path in args.path:

        # for each path provided search for its info
        try:
            total, used, free = shutil.disk_usage(path)
        except Exception as e:
            print(e)
            print("please provide a valid path")
            return
        # store each disk in a dict and append them to the list
        gb = 1024 ** 3
        disk = { 
            "path": path,
            "size": f"{total / gb:.2f}",
            "used": f"{used / gb:.2f}",
            "free": f"{free / gb:.2f}",
            "usage": 100 * used/total
        }
        result.append(disk)
    if caller == "__main__":
        view_disks(result, args)
    elif caller == "report":
        return create_report(result, diskconfig)
    return

