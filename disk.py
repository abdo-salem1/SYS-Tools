import argparse, subprocess

class Disk():
    path = ""
    size = ""
    used = ""
    avail = ""
    usage = ""
    mount = ""

    def __init__(self, path: str , size: str, used: str, avail: str, usage: str, mount: str):
        self.path = path
        self.size = size
        self.used = used
        self.avail = avail
        self.usage = usage
        self.mount = mount

    def __str__(self) -> str:
        message = (
            f"Disk Usage for: {self.path}\n"
            f"Total: {self.size}\n"
            f"Used: {self.used}\n"
            f"Free: {self.avail}"
        )
        return message
        

parser = argparse.ArgumentParser(
    prog="system tools", 
    description="A tool that helps you: "
    "View disk usage and free space" \
    ",analyse logs and failed auth" \
    ",create backups" \
    ",create reports"
)


subParser = parser.add_subparsers(
    dest="command", required=True, help="Avilable commands"
)


diskparser = subParser.add_parser(
    "disk", help="view disk usage and free space"
)


diskparser.add_argument(
    "path", 
    help="provide one or more path(s) for the disk(s) you want to view",
    nargs='+',
    type=str,
)


diskparser.add_argument(
    "-t", "--threshold",
    help="default = 80",
    type=float,
    default=80
)

args = parser.parse_args()

def showDisk(disk, threshold):
    print(disk)
    if int(disk.usage.strip('%')) > threshold:
        print(f"WARNING: usage is above {threshold}%")



result = []
if args.command == "disk":
    for path in args.path:
        output = subprocess.run(f"df -h | grep '^{path}'", shell=True, capture_output=True, text=True).stdout
        output = output.split()
        for i in range(len(output)):
            disk = Disk(
                        path=output[0],
                        size=output[1],
                        used=output[2],
                        avail=output[3],
                        usage=output[4],
                        mount=output[5]
                    )
        result.append(disk)

    for i, disk in enumerate(result):
        print("========================================================")
        showDisk(disk=disk, threshold=args.threshold)
        if i == len(result) - 1:
            print("========================================================")

