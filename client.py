import os
import logging

import stripe

logger = logging.getLogger(__name__)

logging.basicConfig(
    level=logging.INFO,
    format='{"time":"%(asctime)s","level":"%(levelname)s","name":"%(name)s","message":"%(message)s"}',
    datefmt="%Y-%m-%d %H:%M:%S",
)

stripe.api_key = os.getenv("STRIPE_SECRET_KEY")


def list_invoices(limit=10):
    """Return recent invoices."""
    try:
        invoices = stripe.Invoice.list(limit=limit)
        result = [inv for inv in invoices.auto_paging_iter()]
        logger.info("Successfully listed invoices", extra={"limit": limit})
        return result
    except stripe.error.StripeError as e:
        logger.error("Failed to list invoices", exc_info=True, extra={"limit": limit})
        raise


def get_invoice(invoice_id):
    """Retrieve a single invoice by ID."""
    try:
        invoice = stripe.Invoice.retrieve(invoice_id)
        logger.info("Successfully retrieved invoice", extra={"invoice_id": invoice_id})
        return invoice
    except stripe.error.StripeError as e:
        logger.error("Failed to retrieve invoice", exc_info=True, extra={"invoice_id": invoice_id})
        raise


if __name__ == "__main__":
    try:
        for inv in list_invoices():
            logger.info(f"Invoice {inv['id']}: total=${inv['total']/100:.2f}")
    except Exception:
        logger.error("Error during invoice listing loop", exc_info=True)