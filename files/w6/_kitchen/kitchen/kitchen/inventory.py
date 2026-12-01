"""Гал тогооны агуулахын (түүхий эдийн нөөцийн) модуль.

Энэ модульд тогооны нөөцийг бүртгэх, зарцуулах, дуусч буй
түүхий эдийг илрүүлэх нийтийн (public) API багтана.

Бүх жишээнд нэг домэйн өгөгдлийг ашигласан болно:
``Гурил`` (``kg``), ``Өндөг`` (``ширхэг``).
"""
from __future__ import annotations

from dataclasses import dataclass


class UnknownItemError(KeyError):
    """Агуулахад бүртгэлгүй түүхий эд нэрлэсэн үед шиднэ."""


class OutOfStockError(ValueError):
    """Нөөц хүрэлцэхгүй байхад зарцуулахыг оролдвол шиднэ."""


@dataclass
class InventoryItem:
    """Агуулахын нэг түүхий эдийн бүртгэл.

    :param name: Түүхий эдийн нэр, жишээ нь ``"Гурил"``.
    :param quantity: Одоогийн нөөц (сөрөг биш).
    :param unit: Хэмжих нэгж, жишээ нь ``"kg"``.
    :param min_level: Энэ түвшнээс доош бол "дуусч байна" гэж үзнэ.
    """

    name: str
    quantity: float
    unit: str
    min_level: float = 0.0


class InventoryManager:
    """Тогооны түүхий эдийн нөөцийг удирдах гол класс.

    Нэрийг том/жижиг үсэг, илүүдэл зайнаас үл хамааран ижил гэж үзнэ.

    Жишээ:

    .. code-block:: python

        >>> inv = InventoryManager()
        >>> _ = inv.add_item("Гурил", 10, "kg", min_level=2)
        >>> inv.consume("Гурил", 3.5)
        6.5
    """

    def __init__(self) -> None:
        self._items: dict[str, InventoryItem] = {}

    # Дотоод туслах функц: нийтийн API-д ОРОХГҮЙ (нэр нормчлол, хэрэглэгч шууд дуудахгүй).
    # TODO(#12): Кирилл/латин галигийг нэгтгэх (жишээ: "Guril" == "Гурил").
    @staticmethod
    def _normalize(name: str) -> str:
        return name.strip().casefold()

    def add_item(self, name: str, quantity: float, unit: str, min_level: float = 0.0) -> InventoryItem:
        """Шинэ түүхий эд бүртгэх, эсвэл байгаа бол нөөцийг нэмэх.

        :param name: Түүхий эдийн нэр.
        :type name: str
        :param quantity: Нэмэх хэмжээ, ``0``-ээс их байх ёстой.
        :type quantity: float
        :param unit: Хэмжих нэгж (``"kg"``, ``"ширхэг"`` гэх мэт).
        :type unit: str
        :param min_level: Доод нөөцийн түвшин.
        :type min_level: float
        :returns: Шинэчлэгдсэн бүртгэл.
        :rtype: InventoryItem
        :raises ValueError: ``quantity`` нь ``0``-ээс бага буюу тэнцүү бол.

        Жишээ:

        .. code-block:: python

            >>> inv = InventoryManager()
            >>> inv.add_item("Өндөг", 30, "ширхэг", min_level=10).quantity
            30
        """
        if quantity <= 0:
            raise ValueError("quantity нь 0-ээс их байх ёстой")
        key = self._normalize(name)
        item = self._items.get(key)
        if item is None:
            item = InventoryItem(name.strip(), quantity, unit, min_level)
            self._items[key] = item
        else:
            item.quantity += quantity
        return item

    def get_item(self, name: str) -> InventoryItem:
        """Түүхий эдийн бүртгэлийг нэрээр нь авах.

        :param name: Түүхий эдийн нэр.
        :type name: str
        :returns: Тухайн түүхий эдийн бүртгэл.
        :rtype: InventoryItem
        :raises UnknownItemError: Бүртгэлгүй нэр байвал.

        Жишээ:

        .. code-block:: python

            >>> inv = InventoryManager()
            >>> _ = inv.add_item("Гурил", 10, "kg")
            >>> inv.get_item("гурил").unit
            'kg'
        """
        try:
            return self._items[self._normalize(name)]
        except KeyError:
            raise UnknownItemError(name) from None

    def consume(self, name: str, amount: float) -> float:
        """Түүхий эдийн нөөцөөс зарцуулах.

        :param name: Түүхий эдийн нэр.
        :type name: str
        :param amount: Зарцуулах хэмжээ, ``0``-ээс их.
        :type amount: float
        :returns: Зарцуулалтын дараах үлдэгдэл.
        :rtype: float
        :raises UnknownItemError: Бүртгэлгүй нэр байвал.
        :raises OutOfStockError: Үлдэгдэл ``amount``-аас бага бол.
        :raises ValueError: ``amount`` нь ``0``-ээс бага буюу тэнцүү бол.

        Жишээ:

        .. code-block:: python

            >>> inv = InventoryManager()
            >>> _ = inv.add_item("Гурил", 10, "kg")
            >>> inv.consume("Гурил", 3.5)
            6.5
        """
        if amount <= 0:
            raise ValueError("amount нь 0-ээс их байх ёстой")
        item = self.get_item(name)
        if item.quantity < amount:
            raise OutOfStockError(f"{item.name}: үлдэгдэл {item.quantity} {item.unit}")
        item.quantity -= amount
        return item.quantity

    def low_stock(self) -> list[InventoryItem]:
        """Доод түвшинд хүрсэн (дуусч буй) түүхий эдүүдийг жагсаах.

        :returns: ``quantity <= min_level`` нөхцөлийг хангасан бүртгэлүүд,
            нэрээр нь цагаан толгойн дарааллаар.
        :rtype: list[InventoryItem]

        Жишээ:

        .. code-block:: python

            >>> inv = InventoryManager()
            >>> _ = inv.add_item("Гурил", 10, "kg", min_level=2)
            >>> _ = inv.consume("Гурил", 8.5)
            >>> [i.name for i in inv.low_stock()]
            ['Гурил']
        """
        return sorted(
            (i for i in self._items.values() if i.quantity <= i.min_level),
            key=lambda i: i.name,
        )
