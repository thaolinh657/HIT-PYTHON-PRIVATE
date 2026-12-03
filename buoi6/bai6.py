class StandardDelivery:
    def fee(self, distance):
        return 15000 + 3000 * distance

class ExpressDelivery:   
    def fee(self, distance):
        return 25000 + 5000 * distance

class Order:
    def __init__(self, price, service):
        self.price = price
        self.service = service

    def total(self, distance):
        return self.price + self.service.fee(distance)

order_standard = Order(100000, StandardDelivery())
order_express = Order(100000, ExpressDelivery())

print(order_standard.total(4))  
print(order_express.total(4))

from abc import ABC, abstractmethod

class Notification(ABC):
    @abstractmethod
    def send(self, message):
        pass
class IncompleteNotification(Notification):
    def send(self, message):
        return f"Incomplete:  + {message}"

class SMSNotification(Notification):
    def send(self, message):
        return f"SMS:  + {message}"
