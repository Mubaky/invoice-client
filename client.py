import os

import stripe

stripe.api_key = os.getenv("STRIPE_SECRET_KEY")


def list_invoices(limit=10):
    """Return recent invoices."""
    invoices = stripe.Invoice.list(limit=limit)
    return [inv for inv in invoices.auto_paging_iter()]


def get_invoice(invoice_id):
    """Retrieve a single invoice by ID."""
    return stripe.Invoice.retrieve(invoice_id)


if __name__ == "__main__":
    for inv in list_invoices():
        print(inv["id"], inv["total"])
