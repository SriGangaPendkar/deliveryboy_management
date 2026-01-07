import models
import database
import os

def test_system():
    # Setup clean DB
    if os.path.exists("delivery_system.db"):
        os.remove("delivery_system.db")
    database.init_db()

    print("Testing Delivery Boy Addition...")
    b1_id = models.add_delivery_boy("John Doe", "555-0101")
    assert b1_id is not None
    print(f"Added Boy ID: {b1_id}")

    print("Testing Order Creation...")
    o1_id = models.create_order("Pizza to Downtown")
    assert o1_id is not None
    print(f"Created Order ID: {o1_id}")

    print("Testing Order Assignment...")
    success = models.assign_order(o1_id, b1_id)
    assert success is True
    print("Order assigned successfully.")

    print("Verifying Status Updates...")
    boys = models.get_all_delivery_boys()
    # Boy should be Busy
    assert boys[0][3] == 'Busy'
    
    orders = models.get_pending_orders()
    # Should be empty as order is assigned
    assert len(orders) == 0

    print("All tests passed!")

if __name__ == "__main__":
    test_system()
