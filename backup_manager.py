
import os
import zipfile
import argparse
from datetime import datetime


def create_backup(source, backup_folder):

    if not os.path.isdir(source):
        print("Source folder not found!")
        return

    os.makedirs(backup_folder, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_name = f"backup_{timestamp}.zip"
    backup_path = os.path.join(backup_folder, backup_name)

    with zipfile.ZipFile(
        backup_path, "w", zipfile.ZIP_DEFLATED
    ) as backup:

        for root, dirs, files in os.walk(source):

            dirs[:] = [
                d for d in dirs
                if os.path.abspath(os.path.join(root, d))
                != os.path.abspath(backup_folder)
            ]

            for file in files:
                file_path = os.path.join(root, file)

                backup.write(
                    file_path,
                    os.path.relpath(file_path, source)
                )

    print("Backup created successfully!")
    print("Backup file:", backup_path)


def restore_backup(backup_path, destination):

    if not os.path.isfile(backup_path):
        print("Backup file not found!")
        return

    if not zipfile.is_zipfile(backup_path):
        print("Invalid ZIP backup!")
        return

    os.makedirs(destination, exist_ok=True)

    destination = os.path.abspath(destination)

    with zipfile.ZipFile(backup_path, "r") as backup:

        for name in backup.namelist():

            target = os.path.abspath(
                os.path.join(destination, name)
            )

            if os.path.commonpath([destination, target]) != destination:
                print("Unsafe backup path detected!")
                return

        backup.extractall(destination)

    print("Backup restored successfully!")
    print("Restore location:", destination)


def main():

    parser = argparse.ArgumentParser(
        description="Backup and Restore Manager"
    )

    parser.add_argument(
        "mode",
        choices=["backup", "restore"]
    )

    parser.add_argument(
        "source",
        help="Source folder for backup or ZIP file for restore"
    )

    parser.add_argument(
        "destination",
        help="Backup folder or restore folder"
    )

    args = parser.parse_args()

    if args.mode == "backup":
        create_backup(args.source, args.destination)

    else:
        restore_backup(args.source, args.destination)


if __name__ == "__main__":
    main()
