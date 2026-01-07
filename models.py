from database import create_connection

def add_delivery_boy(name, phone):
    conn = create_connection()
    sql = ''' INSERT INTO delivery_boys(name, phone, status)
              VALUES(?,?,?) '''
    cur = conn.cursor()
    try:
        cur.execute(sql, (name, phone, 'Available'))
        conn.commit()
        print(f"Success: Delivery Boy {name} added with ID {cur.lastrowid}")
        return cur.lastrowid
    except Exception as e:
        print(f"Error: {e}")
    finally:
        conn.close()

def get_all_delivery_boys():
    conn = create_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM delivery_boys")
    rows = cur.fetchall()
    conn.close()
    return rows

def create_order(details):
    conn = create_connection()
    sql = ''' INSERT INTO orders(details, status)
              VALUES(?,?) '''
    cur = conn.cursor()
    cur.execute(sql, (details, 'Pending'))
    conn.commit()
    print(f"Success: Order created with ID {cur.lastrowid}")
    last_id = cur.lastrowid
    conn.close()
    return last_id

def get_pending_orders():
    conn = create_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM orders WHERE status='Pending'")
    rows = cur.fetchall()
    conn.close()
    return rows

def assign_order(order_id, delivery_boy_id):
    conn = create_connection()
    
    # Check if delivery boy is available
    cur = conn.cursor()
    cur.execute("SELECT status FROM delivery_boys WHERE id=?", (delivery_boy_id,))
    boy = cur.fetchone()
    
    if not boy:
        print("Error: Delivery boy not found.")
        conn.close()
        return False
        
    if boy[0] != 'Available':
        print(f"Error: Delivery boy is currently {boy[0]}.")
        conn.close()
        return False

    try:
        # Assign order and update status
        cur.execute("UPDATE orders SET assigned_to=?, status='Assigned' WHERE id=?", (delivery_boy_id, order_id))
        cur.execute("UPDATE delivery_boys SET status='Busy' WHERE id=?", (delivery_boy_id,))
        conn.commit()
        print(f"Success: Order {order_id} assigned to Delivery Boy {delivery_boy_id}")
        return True
    except Exception as e:
        print(f"Error assigning order: {e}")
        return False
    finally:
        conn.close()
