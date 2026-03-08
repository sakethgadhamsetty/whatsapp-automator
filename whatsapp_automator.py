# ============================================================
#  WhatsApp Message Automator
#  Tools: Python, pywhatkit, datetime
#  Author: Resume Project | B.Tech 2nd Year
# ============================================================

import pywhatkit as kit
import datetime
import time

def send_instant_message(phone_number, message):
    """Send a WhatsApp message instantly (15 sec buffer)."""
    print(f"\n📤 Sending message to {phone_number}...")
    kit.sendwhatmsg_instantly(phone_number, message, wait_time=15, tab_close=True)
    print("✅ Message sent successfully!")

def send_scheduled_message(phone_number, message, hour, minute):
    """Schedule a WhatsApp message at a specific time (24hr format)."""
    print(f"\n⏰ Scheduling message to {phone_number} at {hour}:{minute:02d}...")
    kit.sendwhatmsg(phone_number, message, hour, minute, wait_time=20, tab_close=True)
    print("✅ Scheduled message sent!")

def send_bulk_messages(contacts, message):
    """Send the same message to multiple contacts."""
    print(f"\n📢 Sending bulk messages to {len(contacts)} contacts...")
    for i, number in enumerate(contacts):
        print(f"  Sending to {number} ({i+1}/{len(contacts)})...")
        kit.sendwhatmsg_instantly(number, message, wait_time=15, tab_close=True)
        time.sleep(10)  # Wait between messages to avoid spam detection
    print("✅ All bulk messages sent!")

def send_whatsapp_image(phone_number, image_path, caption=""):
    """Send an image file over WhatsApp."""
    print(f"\n🖼️ Sending image to {phone_number}...")
    kit.sendwhats_image(phone_number, image_path, caption, wait_time=15, tab_close=True)
    print("✅ Image sent successfully!")

def send_to_group(group_id, message):
    """Send a message to a WhatsApp group using group ID."""
    print(f"\n👥 Sending message to group: {group_id}...")
    kit.sendwhatmsg_to_group_instantly(group_id, message, wait_time=15, tab_close=True)
    print("✅ Group message sent!")

def get_scheduled_time(minutes_ahead=2):
    """Returns hour and minute X minutes from now."""
    now = datetime.datetime.now() + datetime.timedelta(minutes=minutes_ahead)
    return now.hour, now.minute

def birthday_reminder(contacts_birthdays):
    """
    Auto-send birthday wishes.
    contacts_birthdays = [{"name": "Rahul", "number": "+91...", "birthday": "03-08"}]
    """
    today = datetime.datetime.now().strftime("%m-%d")
    print("\n🎂 Checking birthday reminders...")
    sent = 0
    for contact in contacts_birthdays:
        if contact["birthday"] == today:
            msg = f"🎉 Happy Birthday {contact['name']}! Wishing you a wonderful day! 🎂🎈"
            send_instant_message(contact["number"], msg)
            sent += 1
    if sent == 0:
        print("No birthdays today!")
    else:
        print(f"✅ Sent {sent} birthday wish(es)!")

# ============================================================
#  MAIN MENU
# ============================================================

def main():
    print("=" * 50)
    print("   📱 WhatsApp Message Automator")
    print("   Built with Python + pywhatkit")
    print("=" * 50)

    # Sample data for demo
    sample_contacts = ["+919876543210", "+919123456789"]
    sample_birthdays = [
        {"name": "Rahul", "number": "+919876543210", "birthday": datetime.datetime.now().strftime("%m-%d")},
    ]

    while True:
        print("\n📋 MENU:")
        print("1. Send Instant Message")
        print("2. Schedule a Message")
        print("3. Send Bulk Messages")
        print("4. Send Image")
        print("5. Send to WhatsApp Group")
        print("6. Birthday Auto-Reminder")
        print("7. Exit")

        choice = input("\nEnter your choice (1-7): ").strip()

        if choice == "1":
            number = input("Enter phone number (with country code, e.g. +919876543210): ")
            msg = input("Enter your message: ")
            send_instant_message(number, msg)

        elif choice == "2":
            number = input("Enter phone number (with country code): ")
            msg = input("Enter your message: ")
            h, m = get_scheduled_time(minutes_ahead=2)
            print(f"  Suggested time: {h}:{m:02d} (2 minutes from now)")
            hour = int(input(f"Enter hour (24-hr, default {h}): ") or h)
            minute = int(input(f"Enter minute (default {m}): ") or m)
            send_scheduled_message(number, msg, hour, minute)

        elif choice == "3":
            print(f"  Using sample contacts: {sample_contacts}")
            msg = input("Enter message to send to all: ")
            send_bulk_messages(sample_contacts, msg)

        elif choice == "4":
            number = input("Enter phone number (with country code): ")
            path = input("Enter full path to image file: ")
            caption = input("Enter caption (optional): ")
            send_whatsapp_image(number, path, caption)

        elif choice == "5":
            group_id = input("Enter WhatsApp Group ID: ")
            msg = input("Enter group message: ")
            send_to_group(group_id, msg)

        elif choice == "6":
            birthday_reminder(sample_birthdays)

        elif choice == "7":
            print("\n👋 Goodbye! Automator stopped.")
            break

        else:
            print("❌ Invalid choice! Please enter 1-7.")

if __name__ == "__main__":
    main()
