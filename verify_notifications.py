from utils import get_notifications, mark_notifications_read, delete_read_notifications, load_data, save_data

def test_notifications():
    print("Testing Notification System...")
    
    # 1. Setup: Ensure we have some notifications
    data = load_data()
    # Force some state
    data['notifications'] = [
        {"id": "1", "title": "Test 1", "message": "Msg 1", "read": False, "type": "info"},
        {"id": "2", "title": "Test 2", "message": "Msg 2", "read": True, "type": "success"}
    ]
    save_data(data)
    print("Initialized with 1 unread and 1 read notification.")

    # 2. Test Get
    notifs = get_notifications()
    assert len(notifs) == 2
    print("get_notifications() passed.")

    # 3. Test Mark Read
    mark_notifications_read()
    data = load_data()
    all_read = all(n['read'] for n in data['notifications'])
    assert all_read
    print("mark_notifications_read() passed. All notifications are now read.")

    # 4. Test Delete Read
    delete_read_notifications()
    data = load_data()
    assert len(data['notifications']) == 0
    print("delete_read_notifications() passed. All read notifications deleted.")
    
    print("\nSUCCESS: Notification logic verified!")

if __name__ == "__main__":
    test_notifications()
