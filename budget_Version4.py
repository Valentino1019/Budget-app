class Category:
    """Clase para gestionar una categoría en una aplicación de presupuesto."""

    def __init__(self, name: str):
        self.name: str = name
        self.balance: float = 0.0
        self.ledger: List[Dict[str, object]] = []

    def deposit(self, amount: float, description: str = "") -> None:
        """Agrega un depósito al libro y aumenta el saldo."""
        self.ledger.append({"amount": amount, "description": description})
        self.balance += amount

    def withdraw(self, amount: float, description: str = "") -> bool:
        """Retira fondos si hay suficiente saldo, lo agrega al libro y disminuye el saldo."""
        if self.check_funds(amount):
            self.balance -= amount
            self.ledger.append({"amount": -amount, "description": description})
            return True
        return False

    def get_balance(self) -> float:
        """Retorna el saldo actual."""
        return self.balance

    def transfer(self, amount: float, other_category: 'Category') -> bool:
        """Transfiere una cantidad a otra categoría si hay fondos suficientes."""
        if self.check_funds(amount):
            self.withdraw(amount, f"Transfer to {other_category.name}")
            other_category.deposit(amount, f"Transfer from {self.name}")
            return True
        return False

    def check_funds(self, amount: float) -> bool:
        """Verifica si hay fondos suficientes para un retiro o transferencia."""
        return amount <= self.balance

    def __str__(self) -> str:
        """Devuelve una cadena formateada del libro de movimientos."""
        title = f"{self.name:*^30}\n"
        items = ""
        for entry in self.ledger:
            desc = entry["description"][:23].ljust(23)
            amt = f"{entry['amount']:.2f}".rjust(7)
            items += f"{desc}{amt}\n"
        total = f"Total: {self.balance:.2f}"
        return title + items + total


def create_spend_chart(categories: List[Category]) -> str:
    """Crea un gráfico de barras con el gasto de cada categoría."""
    spent = []
    names = []
    for cat in categories:
        spent_amount = sum(-entry["amount"] for entry in cat.ledger if entry["amount"] < 0)
        spent.append(spent_amount)
        names.append(cat.name)

    total_spent = sum(spent)
    # Calcula los porcentajes redondeando hacia abajo a la decena más cercana
    percentages = [int((s / total_spent) * 10) * 10 for s in spent] if total_spent > 0 else [0]*len(spent)

    chart = "Percentage spent by category\n"
    # Dibuja el gráfico desde el 100% al 0% en decrementos de 10
    for i in range(100, -1, -10):
        chart += str(i).rjust(3) + "| "
        for p in percentages:
            chart += "o  " if p >= i else "   "
        chart += "\n"

    chart += "    " + "-" * (len(categories) * 3 + 1) + "\n"

    max_len = max(len(name) for name in names)
    # Añade los nombres de las categorías en vertical
    for i in range(max_len):
        chart += "     "
        for name in names:
            chart += (name[i] + "  ") if i < len(name) else "   "
        if i < max_len - 1:
            chart += "\n"

    return chart