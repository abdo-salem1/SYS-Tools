import subprocess 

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
        if int(disk["usage"].strip("%")) > args.threshold:
            print(f"WARNING: usage is above {args.threshold}%")
        if i == len(result) - 1:
            print("========================================================")


def Handle_disk_command(args):
    result = []
    for path in args.path:

        # for each path provided search for its info
        output = subprocess.run(f"df -h | grep '^{path}'", shell=True, capture_output=True, text=True).stdout
        output = output.split()

        # store each disk in a dict and append them to the list
        disk = { 
            "path": f"{path}",
            "size": output[1],
            "used": output[2],
            "free": output[3],
            "usage": output[4],
            "mount": output[5]
        }
        result.append(disk)     
    view_disks(result, args)
    return

