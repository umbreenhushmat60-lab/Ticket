import random

def create_receipt(source, destination, time, price, qty):
    ticket_no = random.randint(10000,99999)

    total = price * qty

    return f"""
Ticket No: {ticket_no}
From: {source}
To: {destination}
Time: {time}
Total: Rs.{total}
"""