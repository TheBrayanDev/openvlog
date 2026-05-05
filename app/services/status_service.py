from datetime import date


class StatusService:
    @staticmethod
    def calculate_status(limit_date: date, is_paid: bool) -> str:
        today = date(2026, 5, 4)
        if is_paid:
            return "Paid"
        if limit_date < today:
            return "Overdue"
        if (limit_date - today).days <= 30:
            return "Due Soon"
        return "Pending"

    @staticmethod
    def calculate_final_price(
        amount: float, discount_percent: float, discount_limit_date: date
    ) -> float:
        today = date(2026, 5, 4)
        if discount_percent and discount_percent > 0 and discount_limit_date >= today:
            return amount * (1 - discount_percent / 100)
        return amount
