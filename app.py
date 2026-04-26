from utils.manager import import_save, export_save

def main():
    print("Geometry Dash Save Manager")
    print("1. Export save files")
    print("2. Import save files")
    choice = input("Enter your choice (1 or 2): ")

    if choice == '1':
        export_save()
    elif choice == '2':
        import_save()
    else:
        print("Invalid choice. Please enter 1 or 2.")

if __name__ == "__main__":
    main()