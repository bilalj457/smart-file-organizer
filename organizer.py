import os
import shutil
import hashlib


def get_category(filename):
    extension = os.path.splitext(filename)[1].lower()

    if extension in [".jpg", ".jpeg", ".png", ".gif"]:
        return "Images"

    elif extension in [".pdf", ".docx", ".doc", ".txt"]:
        return "Documents"

    elif extension in [".mp4", ".mkv", ".avi"]:
        return "Videos"

    elif extension in [".mp3", ".wav"]:
        return "Audio"

    elif extension in [".zip", ".rar"]:
        return "Archives"

    else:
        return "Others"


def get_files(folder):
    files = []

    for filename in os.listdir(folder):
        path = os.path.join(folder, filename)

        if os.path.isfile(path):
            files.append(path)

    return files


def organize_files(folder):
    files = get_files(folder)

    if not files:
        print("No files found in this folder.")
        return

    print("\n===== Organization Preview =====")

    for file in files:
        filename = os.path.basename(file)
        category = get_category(filename)
        print(filename, "->", category)

    answer = input("\nDo you want to organize these files? (yes/no): ")

    if answer.lower() != "yes":
        print("Organization cancelled.")
        return

    for file in files:
        filename = os.path.basename(file)
        category = get_category(filename)

        destination_folder = os.path.join(folder, category)
        os.makedirs(destination_folder, exist_ok=True)

        destination = os.path.join(destination_folder, filename)

        if os.path.exists(destination):
            print("Skipped because file already exists:", filename)
            continue

        shutil.move(file, destination)
        print("Moved:", filename, "to", category)

    print("\nFiles organized successfully!")


def get_file_hash(filepath):
    hasher = hashlib.sha256()

    with open(filepath, "rb") as file:
        while True:
            data = file.read(4096)

            if not data:
                break

            hasher.update(data)

    return hasher.hexdigest()


def find_duplicates(folder):
    files = []

    for root, directories, filenames in os.walk(folder):
        directories[:] = [
            name for name in directories
            if name != "_Duplicates"
        ]

        for filename in filenames:
            filepath = os.path.join(root, filename)
            files.append(filepath)

    hashes = {}

    for filepath in files:
        file_hash = get_file_hash(filepath)

        if file_hash in hashes:
            hashes[file_hash].append(filepath)
        else:
            hashes[file_hash] = [filepath]

    duplicates = []

    print("\n===== Duplicate Files =====")

    for file_list in hashes.values():
        if len(file_list) > 1:
            print("\nDuplicate group:")

            for filepath in file_list:
                print(filepath)

            duplicates.append(file_list)

    if not duplicates:
        print("No duplicate files found.")

    return duplicates


def move_duplicates(folder, duplicates):
    if not duplicates:
        print("There are no duplicates to move.")
        return

    answer = input(
        "\nMove extra duplicate copies to _Duplicates? (yes/no): "
    )

    if answer.lower() != "yes":
        print("Duplicate moving cancelled.")
        return

    duplicate_folder = os.path.join(folder, "_Duplicates")
    os.makedirs(duplicate_folder, exist_ok=True)

    for file_list in duplicates:
        for filepath in file_list[1:]:
            filename = os.path.basename(filepath)
            destination = os.path.join(duplicate_folder, filename)

            count = 1

            while os.path.exists(destination):
                name, extension = os.path.splitext(filename)
                new_name = name + "_" + str(count) + extension
                destination = os.path.join(
                    duplicate_folder, new_name
                )
                count += 1

            shutil.move(filepath, destination)
            print("Moved duplicate:", filename)

    print("\nDuplicate files moved successfully!")


def main():
    print("===== Smart File Organizer =====")

    folder = input("Enter folder path: ").strip().strip('"')

    if not os.path.isdir(folder):
        print("Invalid folder path.")
        return

    while True:
        print("\n===== Main Menu =====")
        print("1. Organize Files")
        print("2. Find Duplicate Files")
        print("3. Move Duplicate Files")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            organize_files(folder)

        elif choice == "2":
            find_duplicates(folder)

        elif choice == "3":
            duplicates = find_duplicates(folder)
            move_duplicates(folder, duplicates)

        elif choice == "4":
            print("Thank you for using Smart File Organizer!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()