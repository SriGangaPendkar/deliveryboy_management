import models
import database
import sys

def print_menu():
    print("\n--- Delivery Boy Management System ---")
    print("1. Add New Delivery Boy")
    print("2. View All Delivery Boys")
    print("3. Create New Order")
    print("4. View Pending Orders")
    print("5. Assign Order")
    print("6. Mark Order Delivered")
    print("7. Exit")
    print("-------------------------------------")

def main():
    # Ensure DB is initialized
    database.init_db()

    while True:
        print_menu()
        choice = input("Enter your choice (1-7): ")

        if choice == '1':
            name = input("Enter Name: ")
            phone = input("Enter Phone: ")
            models.add_delivery_boy(name, phone)
        
        elif choice == '2':
            boys = models.get_all_delivery_boys()
            print("\nID | Name | Phone | Status")
            print("-" * 30)
            for boy in boys:
                print(f"{boy[0]} | {boy[1]} | {boy[2]} | {boy[3]}")
        
        elif choice == '3':
            details = input("Enter Order Details: ")
            models.create_order(details)
            
        elif choice == '4':
            orders = models.get_pending_orders()
            if not orders:
                print("No pending orders.")
            else:
                print("\nID | Details | Status")
                print("-" * 30)
                for order in orders:
                    print(f"{order[0]} | {order[1]} | {order[2]}")

        elif choice == '5':
            # Show pending orders first
            print("\n--- Pending Orders ---")
            orders = models.get_pending_orders()
            for order in orders:
                print(f"ID: {order[0]}, Details: {order[1]}")
            
            # Show available boys
            print("\n--- Available Delivery Boys ---")
            boys = models.get_all_delivery_boys()
            available_boys = [b for b in boys if b[3] == 'Available']
            for boy in available_boys:
                print(f"ID: {boy[0]}, Name: {boy[1]}")

            if not orders:
                print("No pending orders to assign.")
                continue
                
            if not available_boys:
                print("No available delivery boys.")
                continue

            try:
                order_id = int(input("\nEnter Order ID to assign: "))
                boy_id = int(input("Enter Delivery Boy ID: "))
                models.assign_order(order_id, boy_id)
            except ValueError:
                print("Invalid input. Please enter numeric IDs.")

        elif choice == '6':
            try:
                order_id = int(input("Enter Order ID to mark as delivered: "))
                models.complete_order(order_id)
            except ValueError:
                print("Invalid input. Please enter numeric Order ID.")

        elif choice == '7':
            print("Exiting system. Goodbye!")
            sys.exit()
        
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
