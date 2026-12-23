"""split_spend.py - hosted, external and unknown spend in one view."""
def summary(hosted, external_est, invoice_external):
    gap = round(invoice_external - external_est, 2)
    total = round(hosted + invoice_external, 2)
    return {"hosted": hosted, "external": invoice_external, "total": total,
            "unrecorded": gap, "unrecorded_share": round(gap / total, 3)}

if __name__ == "__main__":
    print(summary(hosted=4200.0, external_est=1800.0, invoice_external=2350.0))
