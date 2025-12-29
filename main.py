def main():

    while True:
        print("\n(1) Display Vending Machine Items")
        print("(2) Purchase")
        print("(3) Exit")

        choice = input("> ")

        if choice == "1":
            # display_items()
            print("displaying items...")
        elif choice == "2":
            # purchase_menu()
            print("displaying purchase menu...")
        elif choice == "3":
            print("Thank you!")
            break

if __name__ == "__main__":
    main()

