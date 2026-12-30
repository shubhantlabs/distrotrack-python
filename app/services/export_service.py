"""Export distribution orders to a CSV file (opens in Excel)."""

import csv
import io

from app.models.distribution_header import DistributionHeader


def orders_to_csv():
    """Return all distribution orders as CSV text."""
    orders = DistributionHeader.all()
    output = io.StringIO()
    if not orders:
        return "code_distribution,qty\n"
    writer = csv.DictWriter(output, fieldnames=list(orders[0].keys()))
    writer.writeheader()
    writer.writerows(orders)
    return output.getvalue()
