from vending_machine.inventory import InventoryLoader
from vending_machine.vending_machine import VendingMachine
from vending_machine.vending_machine_cli import VendingMachineCLI

def main():

    inventory = InventoryLoader.load_inventory("vendingmachine.csv")
    machine = VendingMachine(inventory)
    cli = VendingMachineCLI(machine)

    while True:
        print("\n(1) Display Vending Machine Items")
        print("(2) Purchase")
        print("(3) Exit")

        choice = input("> ")

        if choice == "1":
            # display_items()
            cli.display_items()
        elif choice == "2":
            # purchase_menu()
            print("displaying purchase menu...")
        elif choice == "3":
            print("Thank you!")
            break

if __name__ == "__main__":
    main()

