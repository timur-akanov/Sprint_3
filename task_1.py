import datetime

class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

# 1. Напиши геттеры
    @property
    def name_items(self):
        return self.__name_items
   
    @property
    def number_items(self):
        return self.__number_items
    
# 2. Добавь товар в чек
    def add_item_to_cheque(self, name):
        if len(name) == 0 or len(name) > 40:
            raise ValueError('Нельзя добавить товар, если в его названии нет символов или их больше 40')
        if name not in self.__item_price:
            raise NameError('Позиция отсутствует в товарном справочнике')
        self.__name_items.append(name)
        self.__number_items += 1

# 3. Удали товар из чека   
    def delete_item_from_check(self, name):
        if name not in self.__name_items:
            raise NameError('Позиция отсутствует в чеке')
        self.__name_items.remove(name)
        self.__number_items -= 1

# 4. Посчитай общую стоимость товаров
    def check_amount(self):
        # сумма по ценам текущих товаров
        total = sum(self.__item_price[name] for name in self.__name_items)
        # если в чеке больше 10 товаров — скидка 10%
        if self.__number_items > 10:
            total *= 0.9
        return total
    
# 5 
    def twenty_percent_tax_calculation(self):
        twenty_percent_tax = []
        total = []

        for name in self.__name_items:
            if self.__tax_rate.get(name) == 20:
                twenty_percent_tax.append(name)
                total.append(self.__item_price[name])

        subtotal = sum(total)
        if self.__number_items > 10:
            subtotal *= 0.9

        NDS = subtotal * 0.2
        return round(NDS, 2)

# 6 
    def ten_percent_tax_calculation(self):
        ten_percent_tax = []
        total = []
        
        for name in self.__name_items:
            if self.__tax_rate.get(name) == 10:
                ten_percent_tax.append(name)
                total.append(self.__item_price[name])
        
        subtotal = sum(total)
        if self.__number_items > 10:
            subtotal *= 0.9 
        NDS = subtotal * 0.1
        return round(NDS, 2)

# 7. Посчитай общую сумму налогов
    def total_tax(self):
        return round(self.twenty_percent_tax_calculation() + self.ten_percent_tax_calculation(), 2)

# 8 
    @staticmethod
    def get_telephone_number(telephone_number):
        s = str(telephone_number)
        if not s.isdigit():
            raise ValueError('Необходимо ввести цифры')
        if len(s) != 10:
            raise ValueError('Необходимо ввести 10 цифр после "+7"')
        return f'+7{s}'


# Пример: добавление товаров и расчёты
collector = OnlineSalesRegisterCollector()

# Добавим 3 товара
collector.add_item_to_cheque('чипсы')
collector.add_item_to_cheque('кола')
collector.add_item_to_cheque('молоко')

print(collector.name_items)        # ['чипсы', 'кола', 'молоко']
print(collector.number_items)      # 3
print(collector.check_amount())    # 50 + 100 + 55 = 205
print(collector.twenty_percent_tax_calculation())  # НДС 20% для чипсов и колы: (50+100)*0.2 = 30.0
print(collector.ten_percent_tax_calculation())     # НДС 10% для молока: 55*0.1 = 5.5
print(collector.total_tax())       # 35.5

# Пример: скидка при >10 товарах
big = OnlineSalesRegisterCollector()
for _ in range(11):
    big.add_item_to_cheque('чипсы')   # 11 * 50
print(big.number_items)              # 11
print(big.check_amount())            # 11*50 * 0.9 = 495.0 (со скидкой)
print(big.twenty_percent_tax_calculation())  # (11*50)*0.9*0.2 = 99.0

# Пример: удаление товара
collector.delete_item_from_check('кола')
print(collector.name_items)     # ['чипсы', 'молоко']
print(collector.number_items)   # 2

# Примеры ошибок
try:
    collector.add_item_to_cheque('')   # пустое название
except ValueError as e:
    print(e)   # Нельзя добавить товар, если в его названии нет символов или их больше 40

try:
    collector.add_item_to_cheque('хлеб')   # в справочнике нет
except NameError as e:
    print(e)   # Позиция отсутствует в товарном справочнике

# Пример использования телефонного метода
print(OnlineSalesRegisterCollector.get_telephone_number(9123456789))  # '+79123456789'

try:
    OnlineSalesRegisterCollector.get_telephone_number('8(912)345-6789')
except ValueError as e:
    print(e)  # Необходимо ввести цифры
