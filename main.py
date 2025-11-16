from strategy.payment_strategy import ShoppingCart, CreditCardPayment, PayPalPayment, BitcoinPayment
from chain_of_responsibility.logger_chain import ConsoleLogger, FileLogger, ErrorLogger, LogLevel
from iterator.book_collection import Library, Book
from proxy.image_proxy import ProxyImage, BankAccountProxy
from bridge.device_bridge import TV, Radio, RemoteControl, AdvancedRemoteControl, Circle, VectorRenderer, RasterRenderer
from adapter.media_adapter import EnhancedAudioPlayer, CelsiusThermometer, FahrenheitThermometer, TemperatureAdapter

def demonstrate_strategy():
    print("=== 1. STRATEGY PATTERN ===")
    cart = ShoppingCart()
    cart.add_item("Ноутбук", 50000)
    cart.add_item("Мышь", 1500)
    
    # Оплата кредитной картой
    cart.set_payment_strategy(CreditCardPayment("1234-5678-9012-3456", "123"))
    cart.checkout()
    print()
    
    # Оплата через PayPal
    cart.add_item("Клавиатура", 3000)
    cart.set_payment_strategy(PayPalPayment("arina@example.com"))
    cart.checkout()
    print()

def demonstrate_chain_of_responsibility():
    print("=== 2. CHAIN OF RESPONSIBILITY ===")
    # Создаем цепочку логгеров
    console_logger = ConsoleLogger(LogLevel.INFO)
    file_logger = FileLogger(LogLevel.DEBUG)
    error_logger = ErrorLogger(LogLevel.ERROR)
    
    # Настраиваем цепочку
    console_logger.set_next(file_logger).set_next(error_logger)
    
    # Тестируем логирование
    console_logger.log_message(LogLevel.INFO, "Это информационное сообщение")
    console_logger.log_message(LogLevel.DEBUG, "Это отладочное сообщение")
    console_logger.log_message(LogLevel.ERROR, "Это сообщение об ошибке")
    print()

def demonstrate_iterator():
    print("=== 3. ITERATOR PATTERN ===")
    library = Library()
    library.add_book(Book("Война и мир", "Лев Толстой"))
    library.add_book(Book("Преступление и наказание", "Федор Достоевский"))
    library.add_book(Book("Мастер и Маргарита", "Михаил Булгаков"))
    
    iterator = library.create_iterator()
    print("Книги в библиотеке:")
    while iterator.has_next():
        book = iterator.next()
        print(f"  - {book}")
    print()

def demonstrate_proxy():
    print("=== 4. PROXY PATTERN ===")
    # Прокси для изображения
    image = ProxyImage("photo.jpg")
    print("Первый вызов display():")
    image.display()  # Загружается с диска
    print("Второй вызов display():")
    image.display()  # Используется уже загруженное изображение
    
    # Защитный прокси для банковского счета
    print("\nБанковский счет:")
    user_account = BankAccountProxy(1000, is_admin=False)
    admin_account = BankAccountProxy(1000, is_admin=True)
    
    print("Попытка снятия пользователем:")
    user_account.withdraw(500)
    
    print("Попытка снятия администратором:")
    admin_account.withdraw(500)
    print()

def demonstrate_bridge():
    print("=== 5. BRIDGE PATTERN ===")
    # Мост для устройств
    tv = TV()
    radio = Radio()
    
    print("Пульт для телевизора:")
    tv_remote = RemoteControl(tv)
    tv_remote.toggle_power()
    tv_remote.volume_up()
    tv_remote.channel_up()
    
    print("\nПродвинутый пульт для радио:")
    radio_remote = AdvancedRemoteControl(radio)
    radio_remote.toggle_power()
    radio_remote.volume_up()
    radio_remote.mute()
    
    # Мост для фигур
    print("\nМост для фигур:")
    vector_circle = Circle(VectorRenderer(), 5)
    raster_circle = Circle(RasterRenderer(), 10)
    
    vector_circle.draw()
    raster_circle.draw()
    print()

def demonstrate_adapter():
    print("=== 6. ADAPTER PATTERN ===")
    # Адаптер для медиаплеера
    player = EnhancedAudioPlayer()
    
    player.play("mp3", "song.mp3")
    player.play("mp4", "movie.mp4")
    player.play("vlc", "video.vlc")
    player.play("avi", "film.avi")
    
    # Адаптер для термометров
    print("\nАдаптер для термометров:")
    celsius_thermo = CelsiusThermometer()
    fahrenheit_thermo = FahrenheitThermometer()
    adapter = TemperatureAdapter(fahrenheit_thermo)
    
    print(f"Температура в Цельсиях: {celsius_thermo.get_temperature()}°C")
    print(f"Температура в Фаренгейтах: {fahrenheit_thermo.get_temperature_f()}°F")
    print(f"Температура через адаптер: {adapter.get_temperature()}°C")
    print()

def main():
    print("ДЕМОНСТРАЦИЯ ПОВЕДЕНЧЕСКИХ И СТРУКТУРНЫХ ПАТТЕРНОВ")
    print("=" * 50)
    
    demonstrate_strategy()
    demonstrate_chain_of_responsibility()
    demonstrate_iterator()
    demonstrate_proxy()
    demonstrate_bridge()
    demonstrate_adapter()
    
    print("Все паттерны успешно продемонстрированы!")

if __name__ == "__main__":
    main()