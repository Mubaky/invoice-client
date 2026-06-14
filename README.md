# invoice-client

Minimal client for fetching and listing Stripe invoices.

## Usage

```python
from client import list_invoices

for inv in list_invoices(limit=10):
    print(inv["id"], inv["total"])
```
