import subprocess, re
from datetime import datetime


def find_old_backups(args, filename):
    backup_pattern = rf"({filename}_backup_)(.*)\.tar\.gz"

    lsCmd = f"sudo ls {args.dest} | grep '{filename}_backup_.*'"
    backups = subprocess.run(lsCmd, shell=True, capture_output=True, text=True).stdout
    backups = backups.split()

    backup_list = []

    for backup in backups:
        match = re.search(backup_pattern, backup)
        if match:
            name = match.group(0)
            date = match.group(2)

            date = datetime.strptime(date, "%a-%b-%d-%H:%M:%S-EET-%Y")

            backup_dict = {
                "name": name,
                "date": date
            }

            backup_list.append(backup_dict)

    return backup_list

def delete_old_backups(args, filename):
    backups = find_old_backups(args, filename)
    sorted_backups = sorted(backups, key=lambda dict : dict["date"], reverse=True)
    num = 0
    keep = int(args.keep) * -1

    for backup in sorted_backups[:keep]:
        deleteCmd = f"sudo rm -rf {args.dest}{backup["name"]}"
        output = subprocess.run(deleteCmd, shell=True, capture_output=True)
        if output.returncode == 0:
            sorted_backups.remove(backup)
            num += 1

    if num != 0:
        print(f"Old backups removed: {num}")
    else:
        print("No old backups were deleted")
    print(f"Backups existing: {len(sorted_backups)}")
    




def Handle_backup_command(args):

    date = subprocess.run("date", shell=True, capture_output=True, text=True).stdout
    date = date.split()
    date = '-'.join(date)

    filename = args.src.split("/")[-1]
    if args.dest[-1] != '/':
        args.dest += '/'
    backupname = f"{args.dest}{filename}_backup_{date}.tar.gz"

    try:
        output = subprocess.run(f"sudo tar -czf {backupname} {args.src}", shell=True, capture_output=True)
        if output.returncode != 0:
            raise ValueError
        
    except ValueError as e:
        print(e)
        print(f"An error has occured please make sure to provide valid paths")

    else:
        print(f"backup of {filename} was created successfully located in {args.dest}")

    delete_old_backups(args, filename)