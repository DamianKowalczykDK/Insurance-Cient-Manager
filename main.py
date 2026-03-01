from datetime import datetime, date
from config import create_client_service, client_service, invoice_service
from src.model.client import Client
from src.model.invoice import InvoiceDict
from src.service.invoice_service import InvoiceService


def main() -> None:
    client1 = Client(
        name='John Doe',
        email='johndoe@example.com',
        insurance_company="PZU",
        car_model="Audi A5",
        car_year=2013,
        price=2500,
        next_payment=date(2026,3,5)
    )

    # client_service.add_client(client1)
    # client_service.confirm_payment("johndoe@example.com")
    # client_service.notify_payment_due_in_days(days_ahead=3)
    """
    Fetches the latest 'number' of invoices from the API.
    """
    # invoice_service.get_invoice(number=3)

    """
    Updates an existing invoice by ID. 
        NOTE: Currently, the data is hardcoded inside the method 
        and should be modified to allow dynamic updates.
    """
    # invoice_service.update_invoice(406516632)

    # print(client_service.generate_monthly_report())

if __name__ == '__main__':
    main()
