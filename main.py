import scanner


def main():
    folder_path = input("Enter the folder path: ")
    print(f"\nStarting scan: {folder_path}")

    scanner.scan_folder(folder_path)

    print("\nScan complete.")


if __name__ == "__main__":
    main()
