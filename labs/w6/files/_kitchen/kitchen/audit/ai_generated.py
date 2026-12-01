class InventoryManager:
    """A powerful class that manages the kitchen inventory.

    This class provides methods such as add_item, consume, low_stock,
    export_to_csv and restock_automatically for full inventory control.
    """

    def add_item(self, name, quantity, unit, min_level=0.0):
        """Adds an item to the inventory.

        Args:
            name: The name of the item.
            quantity: How much to add.
            unit: Unit of measure.
            min_level: Minimum level.

        Returns:
            The InventoryItem. Items are persisted to the database automatically.

        Raises:
            DuplicateItemError: If the item already exists.
        """

    def consume(self, name, amount):
        """Consumes an amount of an item.

        Returns:
            The remaining quantity.

        Raises:
            InsufficientStockError: If there is not enough stock.
            UnknownItemError: If the item is unknown.

        Example:
            >>> inv.consume("flour", 2)
            8
        """

    def low_stock(self):
        """Returns a list of item names that are low on stock. Also sends an
        email notification to the chef via notify_chef()."""

    def export_to_csv(self, path):
        """Exports the inventory to a CSV file."""

    def restock_automatically(self, supplier):
        """Orders missing items from the supplier."""
