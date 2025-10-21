# Ordering logic implemented in PyScript
from js import document

tax_rate = 0.07  # 7% tax

def _checked_value(elem_id):
    el = document.getElementById(elem_id)
    if el and getattr(el, "checked", False):
        try:
            return float(el.value)
        except Exception:
            return 0.0
    return 0.0

def create_order(*_args):
    # clear
    document.getElementById("order_output1").innerText = ""
    document.getElementById("order_output2").innerText = ""
    document.getElementById("order_output3").innerText = ""
    document.getElementById("show").innerText = ""
    # gather customer info
    name = document.getElementById("customer").value or "N/A"
    addr = document.getElementById("address").value or "N/A"
    contact = document.getElementById("contact_number").value or "N/A"

    # items
    ids = [("Mac and Cheese","item1"),
           ("Shrimp","item2"),
           ("Jalapeno Poppers","item3"),
           ("Frozen Yogurt","item4"),
           ("Pears","item5")]
    selected = []
    subtotal = 0.0
    for label, iid in ids:
        price = _checked_value(iid)
        if price > 0:
            selected.append(f"{label} — ${price:.2f}")
            subtotal += price

    tax = subtotal * tax_rate
    total = subtotal + tax

    # display
    if selected:
        document.getElementById("order_output1").innerText = "Items:\n" + "\n".join(selected)
    else:
        document.getElementById("order_output1").innerText = "No items selected."

    document.getElementById("order_output2").innerText = f"Customer: {name} — {contact}"
    document.getElementById("order_output3").innerText = f"Address: {addr}"
    document.getElementById("show").innerText = f"Subtotal: ${subtotal:.2f}  Tax: ${tax:.2f}  Total: ${total:.2f}"