[README_Version3.md](https://github.com/user-attachments/files/23185987/README_Version3.md)
# Gestor de Presupuesto por Categorías

Aplicación en Python para gestionar presupuestos, registrar depósitos y retiros, transferencias entre categorías y visualizar un gráfico de gastos por categoría.

## Uso

Ejemplo de uso básico y pruebas:

```python
from budget import Category, create_spend_chart

# Crear categorías
food = Category("Food")
entertainment = Category("Entertainment")
business = Category("Business")

# Realizar operaciones
food.deposit(1000, "Initial deposit")
food.withdraw(150.25, "Groceries")
food.withdraw(50.75, "Restaurant")
entertainment.deposit(500, "Initial deposit")
entertainment.withdraw(100, "Cinema")
business.deposit(2000, "Initial deposit")
business.withdraw(300, "Client dinner")
food.transfer(100, entertainment)

# Mostrar balances
print(food)
print(entertainment)
print(business)

# Mostrar gráfico de gastos
print(create_spend_chart([food, entertainment, business]))
```

